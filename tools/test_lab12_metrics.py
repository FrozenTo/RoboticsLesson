"""Synthetic unit tests only; not laboratory results."""
import unittest
import lab12_metrics as m


def samples(trial, config, n=1000, dt=10):
    return [dict(trial_id=trial, config=config, t_ms=str(i*dt), seq=str(i),
                 adc=str(100+i%3), cal_ok='1',
                 p_gauge_kpa=str((0 if i<50 else -20)+(i%3-1)*0.1)) for i in range(n)]


class MeasurementTests(unittest.TestCase):
    def test_timing_and_gaps(self):
        x=samples('t','raw')
        r=m.timing(x)[0]
        self.assertEqual(r['observed_hz'],100)
        self.assertTrue(r['meets_10s_count'])
        self.assertTrue(r['timing_consistent_with_100hz'])
        self.assertEqual(m.timing(x[:20]+x[21:])[0]['missing_sequence_numbers'],1)

    def test_paired_pulse(self):
        w=[dict(trial_id='t',baseline_start_ms='0',baseline_end_ms='500',
                plateau_start_ms='500',plateau_end_ms='1000')]
        x=samples('t','raw',100)+samples('t','opamp',100)
        r=m.pulse(x,w)
        self.assertEqual(r['paired_trials'],1)
        self.assertAlmostEqual(r['paired_snr_change_db']['mean'],0)
        self.assertFalse(r['at_least_30_defined_pairs'])
        with self.assertRaises(ValueError):
            m.pulse(x[:-1],w)
        x[-1]['cal_ok']='0'
        with self.assertRaises(ValueError):
            m.pulse(x,w)

    def test_resolution(self):
        x=[]; windows=[]
        for level in (2,5,8):
            for i in range(10):
                trial=f'{level}_{i}'
                capture=samples(trial,'raw',25,200)
                for r in capture:
                    r['adc']=str(100*level+i)
                x.extend(capture)
                windows.append(dict(trial_id=trial,config='raw',compression_ml=str(level),
                                    reference_kind='model',reference_kpa=str(20*level),
                                    start_ms='0',end_ms='5000'))
        r=m.resolution(x,windows)[0]
        self.assertTrue(r['protocol_complete'])
        self.assertAlmostEqual(r['kpa_per_adc'],0.2)
        self.assertAlmostEqual(r['r_squared'],1)
        self.assertGreater(r['levels'][0]['practical_resolution_kpa_1sigma'],0)

    def test_pump(self):
        x=[dict(t_ms=str(i*1000),pump=str(v),p_kpa=str(-i))
           for i,v in enumerate([0,1,1,0,0,1,0])]
        r=m.pump(x)
        self.assertEqual(r['starts'],2)
        self.assertEqual(r['starts_per_min'],20)
        self.assertEqual(r['duty_percent'],50)
        self.assertEqual(r['complete_on_s']['mean'],1.5)
        x[0]['pump']=''
        with self.assertRaises(ValueError): m.pump(x)

    def test_latency_clock(self):
        x=[dict(station_received_ms='10',robot_command_sent_ms='20',
                atom_sent_ms='99999',clock_basis='station_only')]
        r=m.latency(x)
        self.assertEqual(r['station_to_command_ms']['mean'],10)
        self.assertIsNone(r['atom_to_station_ms'])

    def test_remote_failure_is_not_zero_latency(self):
        x=[dict(poll_interval_s='1',camera_mode='none',result='success',
                send_frame='10',motion_frame='70',video_fps='60'),
           dict(poll_interval_s='1',camera_mode='none',result='refused')]
        r=m.remote(x)[0]
        self.assertEqual(r['attempts'],2)
        self.assertEqual(r['motion_latency_ms']['mean'],1000)
        self.assertEqual(r['failed_or_refused'],1)

    def test_refit_incomplete(self):
        x=[dict(round='1',glass_id='1',picked_from_input='yes',placed_on_workstation='yes',
                picked_from_workstation='yes',placed_in_output='yes'),
           dict(round='1',glass_id='2',picked_from_input='no',placed_on_workstation='n/a',
                picked_from_workstation='n/a',placed_in_output='n/a')]
        r=m.refit(x)
        self.assertEqual(r['passed'],1)
        self.assertEqual(r['failed'],1)
        self.assertEqual(r['unrecorded_or_incomplete'],18)
        self.assertFalse(r['complete'])

    def test_refit_two_glasses_ten_rounds(self):
        x=[dict(round=str(r),glass_id=str(g),picked_from_input='yes',
                placed_on_workstation='yes',picked_from_workstation='yes',
                placed_in_output='yes') for r in range(1,11) for g in (1,2)]
        result=m.refit(x,10,2)
        self.assertEqual(result['passed'],20)
        self.assertEqual(result['unrecorded_or_incomplete'],0)
        self.assertTrue(result['complete'])
        with self.assertRaises(ValueError): m.refit(x)


if __name__=='__main__':
    unittest.main()
