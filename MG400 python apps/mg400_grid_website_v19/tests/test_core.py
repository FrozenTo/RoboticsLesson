"""Offline regression tests; never connect to the physical robot."""
import unittest,struct,time,threading,copy,math
from unittest.mock import patch
from workspace import grid,assembly,store
from robot import feedback as fb,motion,connection,tools,recovery
from robot.tasks import Tasks,Busy,tasks

def state(pose=None,mode=5,**kwargs):
    return dict(online=True,mode=mode,mode_label='Idle' if mode==5 else 'Moving',fault=False,running=False,queued=False,enabled=True,pose=pose or [350,0,-50,0],joints=[0]*4,joint_velocity=[0]*4,position_stable=True,stamp=time.monotonic(),outputs=0,**{})|kwargs

def wait_task(t):
    until=time.monotonic()+3
    while t.snapshot()['busy'] and time.monotonic()<until:time.sleep(.01)
    if t.snapshot()['busy']: raise AssertionError('Task failed to finish')
    return t.snapshot()

class Tests(unittest.TestCase):
    def test_existing_grid_and_cells(self):
        self.assertEqual(len(grid.grid()),50); self.assertEqual(grid.xy('A1'),[401.191,-191.192]);self.assertEqual(grid.cell('F2')['place_z'],-125.52);self.assertTrue(grid.cell('F2')['press']);self.assertEqual(grid.cell('I2')['pick_z'],-150.21)
    def test_calibration_affine(self):
        old=store.config['grid_calibration']; theta=.03; u=[42*math.sin(theta),42*math.cos(theta)];v=[-42*math.cos(theta),42*math.sin(theta)];o=[400,-190]
        points={n:[o[i]+grid.indices(n)[0]*u[i]+grid.indices(n)[1]*v[i] for i in range(2)] for n in grid.REFS};cal=grid.fit(points)
        try:
            store.config['grid_calibration']=cal
            self.assertTrue(all(x<.001 for x in cal['residual_mm'].values()));self.assertAlmostEqual(grid.xy('E3')[0],400+4*u[0]+2*v[0],places=3)
        finally:store.config['grid_calibration']=old
        with self.assertRaises(ValueError):grid.fit({n:[0,0] for n in grid.REFS})
    def test_transfer_preflight(self):
        with patch.object(motion,'above') as m:
            for dest in ['A1','B2','I2']:
                with self.assertRaises(ValueError):assembly.transfer_plan('I2',dest)
            m.assert_not_called()
        self.assertEqual(len(assembly.transfer_plan('I2','F2')),8)
    def test_sequence_preflight(self):
        with self.assertRaises(ValueError):assembly.sequence_plan([dict(source='I2',destination='F2'),dict(source='I2',destination='A1')])
    def test_packet(self):
        p=bytearray(1440);struct.pack_into('<H',p,0,1440);struct.pack_into('<Q',p,48,0x123456789abcdef);struct.pack_into('<Q',p,24,5);struct.pack_into('<Q',p,16,2);struct.pack_into('<4d',p,432,1,2,3,4);struct.pack_into('<4d',p,624,350,2,-50,15);p[1026]=1
        s=fb.decode(p);self.assertEqual(s['pose'],[350,2,-50,15]);self.assertEqual(s['joints'],[1,2,3,4]);self.assertTrue(s['enabled']);self.assertEqual(s['outputs'],2)
        with self.assertRaises(ValueError):fb.decode(bytes(1440))
    def test_mg400_ignores_undocumented_cr_flags(self):
        p=bytearray(1440);struct.pack_into('<H',p,0,1440);struct.pack_into('<Q',p,48,0x123456789abcdef);struct.pack_into('<Q',p,24,5)
        p[1014]=1;p[1028]=1;p[1029]=255
        s=fb.decode(p)|{'online':True,'position_stable':True}
        self.assertTrue(fb.idle(s));self.assertTrue(fb.can_recover(s));self.assertFalse(s['fault']);self.assertEqual(s['raw_cr_flags']['error'],255)
        t=Tasks()
        with patch.object(fb.feedback,'snapshot',return_value=s):
            t.start('test',[],lambda:lambda:None);self.assertEqual(wait_task(t)['status'],'completed')
    def test_mode_and_position_still_gate_motion(self):
        for s in [state(mode=7),state(mode=9),state(mode=10),state(position_stable=False),{'online':False}]:
            self.assertFalse(fb.idle(s))
            with patch.object(fb.feedback,'snapshot',return_value=s):
                with self.assertRaises(ValueError):Tasks().start('move',[],lambda:lambda:None)
    def test_user_feedback_nonzero_velocity(self):
        tracker=fb.Standstill()
        pose=[275.19113337410727,186.80773855507638,-49.99919891357422,19.9644775390625]
        joints=[34.16980031219357,38.76279726513736,49.355004411966,-14.205322265625]
        for i in range(40):
            s=state(pose,joints=joints,joint_velocity=[-2.94134,0,-1.45539,-22.07153],stamp=i*.01)
            s['position_stable']=tracker.update(s)
            self.assertEqual(fb.idle(s),i>=25)
        t=Tasks()
        with patch.object(fb.feedback,'snapshot',return_value=s):
            t.start('test',[],lambda:lambda:None);self.assertEqual(wait_task(t)['status'],'completed')
    def test_position_motion_and_gaps_reject_standstill(self):
        tracker=fb.Standstill()
        for i in range(50):
            s=state([350+i*.03,0,-50,0],stamp=i*.01)
            self.assertFalse(tracker.update(s))
        for i in range(50,90):
            s=state([351.5,0,-50,0],stamp=i*.01)
            stable=tracker.update(s)
        self.assertTrue(stable)
        self.assertFalse(tracker.update(state([351.5,0,-50,0],stamp=2)))
        self.assertFalse(tracker.update(state([351.5,0,-50,0],mode=7,stamp=2.01)))
        self.assertFalse(tracker.update(state([351.5,0,-50,0],stamp=2.02)))
    def test_joint_motion_even_with_constant_xyz_rejected(self):
        tracker=fb.Standstill()
        for i in range(50):
            self.assertFalse(tracker.update(state(joints=[0,0,0,i*.02],stamp=i*.01)))
    def test_recover_already_enabled(self):
        tasks.cancel.clear();log=[]
        with patch.object(fb.feedback,'snapshot',side_effect=lambda:state(queued=True,running=True)),patch.object(tasks,'send',side_effect=lambda c,x:log.append(x)):
            recovery.enable()
        self.assertIn('ClearError()',log);self.assertNotIn('EnableRobot()',log);self.assertTrue(any(x.startswith('SpeedFactor(') for x in log))
    def test_recovery_latch_requires_explicit_recover(self):
        t=Tasks();t.state['recovery']=True
        with patch.object(fb.feedback,'snapshot',side_effect=state):
            with self.assertRaises(ValueError):t.start('move',[],lambda:lambda:None)
            t.start('recover',[],lambda:lambda:None,requires_ready=False,recover=True);self.assertFalse(wait_task(t)['recovery'])
    def test_duplicate_and_stop(self):
        t=Tasks(); log=[]; start=threading.Event()
        def work():t.send('motion','MovL(1,2,3,4)');start.set();t.pause(2);t.send('dashboard','DOExecute(2,1)')
        with patch.object(fb.feedback,'snapshot',side_effect=state),patch.object(connection,'motion',side_effect=lambda c:log.append(c)),patch.object(connection,'dashboard',side_effect=lambda c:log.append(c)):
            t.start('test',['move','pick'],lambda:work);self.assertTrue(start.wait(1))
            with self.assertRaises(Busy):t.start('duplicate',[],lambda:work)
            t.stop();s=wait_task(t)
            self.assertTrue(s['recovery']);self.assertNotIn('DOExecute(2,1)',log);self.assertIn(store.config['stop_command'],log)
    def test_stop_failure_latches(self):
        t=Tasks()
        with patch.object(connection,'dashboard',side_effect=RuntimeError('bad reply')):
            with self.assertRaises(RuntimeError):t.stop()
        self.assertTrue(t.snapshot()['recovery']);self.assertIn('not confirmed',t.snapshot()['error'])
    def test_motion_waits_for_standstill_and_r(self):
        old=store.config['move_timeout_seconds'];store.config['move_timeout_seconds']=2;start=time.monotonic();target=[350,0,-50,30]
        def samples():
            dt=time.monotonic()-start
            if dt<.25:return state([350,0,-50,0],mode=7,running=True)
            if dt<.5:return state(target,mode=7,running=True)
            return state(target)
        try:
            tasks.cancel.clear()
            with patch.object(tasks,'send'),patch.object(fb.feedback,'snapshot',side_effect=samples):motion.move(target)
            self.assertGreaterEqual(time.monotonic()-start,.69)
        finally:store.config['move_timeout_seconds']=old
    def test_disconnected_motion_rejected(self):
        t=Tasks()
        with patch.object(fb.feedback,'snapshot',return_value={'online':False}):
            with self.assertRaises(ValueError):t.start('move',[],lambda:lambda:None)
    def test_invalid_config_is_atomic(self):
        before=copy.deepcopy(store.config)
        with self.assertRaises(ValueError):store.update_config({'speed_factor':10,'safe_z':float('nan')})
        self.assertEqual(before,store.config)
    def test_blind_move_rejected(self):
        tasks.cancel.clear()
        with patch.object(tasks,'send'),patch.object(fb.feedback,'snapshot',return_value={'online':False}):
            with self.assertRaises(RuntimeError):motion.move([350,0,-50,0])

if __name__=='__main__':unittest.main()
