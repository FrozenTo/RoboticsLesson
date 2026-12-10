"""Offline speed, slow movement and partial-edit regressions."""
import unittest, copy
from unittest.mock import patch
from types import SimpleNamespace
from workspace import store,grid,assembly,holders
from robot import motion,feedback as fb,connection
from robot.tasks import tasks,Busy
from test_core import state

class V194(unittest.TestCase):
    def setUp(self):
        self.saved=copy.deepcopy(store.config); tasks.cancel.clear(); p=patch.dict(holders.data,holders.defaults(),clear=True);p.start();self.addCleanup(p.stop)
    def tearDown(self):
        store.config.clear();store.config.update(self.saved);tasks.cancel.clear()
    def test_speed_ceiling(self):
        store.config.update(speed_factor=2,press_speed_factor=20,jog_speed_factor=10)
        with patch.object(tasks,'send',return_value='0,{},SpeedFactor(2);') as send:
            self.assertEqual(motion.speed(20),2);send.assert_called_once_with('dashboard','SpeedFactor(2)')
            self.assertEqual(tasks.snapshot()['applied_speed'],2)
        store.config['speed_factor']=70
        self.assertEqual(motion.effective_speed(20),20)
    def test_speed_endpoint_logic_only_persists_after_ack(self):
        with patch.object(fb.feedback,'snapshot',return_value=state()),patch.object(connection,'dashboard',return_value='0,{},SpeedFactor(5);'),patch.object(store,'save'):
            tasks.update(busy=False,stopping=False,recovery=False,speed_applying=False)
            self.assertEqual(motion.apply_requested_speed(5)['speed_factor'],5)
        with patch.object(fb.feedback,'snapshot',return_value=state()),patch.object(connection,'dashboard',side_effect=RuntimeError('bad reply')),patch.object(store,'save') as save:
            with self.assertRaises(RuntimeError):motion.apply_requested_speed(2)
            save.assert_not_called();self.assertEqual(store.config['speed_factor'],5);self.assertFalse(tasks.snapshot()['speed_applying'])
    def test_speed_busy_or_recovery_rejected(self):
        try:
            with patch.object(fb.feedback,'snapshot',return_value=state()),patch.object(connection,'dashboard') as send:
                for field in ('busy','stopping','recovery','speed_applying'):
                    tasks.update(**{field:True})
                    with self.assertRaises(Busy):motion.apply_requested_speed(5)
                    tasks.update(**{field:False})
                send.assert_not_called()
        finally:tasks.update(busy=False,stopping=False,recovery=False,speed_applying=False)
    def test_separate_approach_caps(self):
        store.config.update(pickup_speed_factor=15,placement_speed_factor=10,press_speed_factor=5)
        t={'xy':[350,0],'z':-125,'press':True}
        with patch.object(motion,'pose',return_value=[350,0,-50,0]),patch.object(motion,'move') as move:
            motion.lower(t,'pick');self.assertEqual(move.call_args.kwargs['rate'],15)
            motion.lower(t,'place');self.assertEqual(move.call_args.kwargs['rate'],5)
            motion.lower(dict(t,press=False),'place');self.assertEqual(move.call_args.kwargs['rate'],10)
    def run_clock(self,pose_at,mode_at,target):
        now=[0.0];sent=[]
        def pause(t):now[0]+=t
        def snap():return state(pose_at(now[0]),mode=mode_at(now[0]),stamp=now[0])
        with patch.object(motion,'time',SimpleNamespace(monotonic=lambda:now[0])),patch.object(tasks,'pause',side_effect=pause),patch.object(tasks,'send',side_effect=lambda c,x:sent.append(x) or '0,{},ok;'),patch.object(fb.feedback,'snapshot',side_effect=snap):
            motion.move(target)
        return now[0],sent
    def test_one_percent_movement_longer_than_original_timeout(self):
        store.config.update(speed_factor=1,move_timeout_seconds=20)
        target=[360,0,-50,0]
        duration,commands=self.run_clock(lambda t:[350+min(t/3,10),0,-50,0],lambda t:5 if t==0 or t>=30 else 7,target)
        self.assertGreater(duration,30);self.assertLess(duration,31);self.assertIn('SpeedFactor(1)',commands)
    def test_stalled_move_fails_even_at_one_percent(self):
        store.config.update(speed_factor=1,move_timeout_seconds=20)
        with self.assertRaisesRegex(TimeoutError,'No measurable movement'):
            self.run_clock(lambda t:[350,0,-50,0],lambda t:5 if t==0 else 7,[360,0,-50,0])
        self.assertEqual(tasks.snapshot()['diagnostic']['final_pose'],[350,0,-50,0])
    def test_partial_cell_edit_preserves_offsets_and_roles(self):
        saved=copy.deepcopy(store.cells)
        try:
            store.cells['E3']={'dx':1.2,'dy':3.4,'role':'Atom station','place_z':-140.59};store.cells['F3']={'dx':-2,'dy':5,'role':'Glass input'}
            with patch.object(grid,'save'):
                grid.update_cells(['E3','F3'],{'pick_z':-150.21})
            self.assertEqual(grid.cell('E3')['dx'],1.2);self.assertEqual(grid.cell('F3')['dx'],-2);self.assertEqual(grid.cell('E3')['place_z'],-140.59);self.assertEqual(grid.cell('F3')['role'],'Glass input')
        finally:store.cells.clear();store.cells.update(saved)
    def test_timeout_scaling_is_bounded(self):
        store.config['move_timeout_seconds']=20
        self.assertEqual(motion.move_timeout(100),20);self.assertEqual(motion.move_timeout(10),200);self.assertEqual(motion.move_timeout(1),1800)

if __name__=='__main__':unittest.main()
