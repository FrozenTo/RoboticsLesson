import copy, unittest
from workspace import holders, grid, store, assembly

class CalibrationReferenceTests(unittest.TestCase):
    def setUp(self):
        self.old=holders.snapshot();self.cfg=copy.deepcopy(store.config);self.cells=copy.deepcopy(store.cells)
        holders.data.clear();holders.data.update(holders.defaults())
    def tearDown(self):
        holders.data.clear();holders.data.update(self.old);store.config.clear();store.config.update(self.cfg);store.cells.clear();store.cells.update(self.cells)
    def h(self, anchor='J5'):
        return {'id':'reference','type':'calibration','anchor':anchor,'rotation':0,'offset':[0,0],'corrections':{}}
    def test_corner_and_center(self):
        h=self.h();holders.data['holders']=[h];holders.validate(holders.snapshot())
        self.assertEqual(holders.footprint(h),['J5']);self.assertEqual(holders.lookup('J5'),(h,'C'))
        self.assertEqual(grid.target('J5')['xy'],[round(x,3) for x in grid.base_xy('J5')])
    def test_hides_old_assignments_without_touching_other_cells(self):
        store.cells.update(J5={'pick_z':-150,'place_z':-150},C2={'pick_z':-150})
        holders.data['holders']=[self.h()];c=grid.cell('J5')
        self.assertIsNone(c['pick_z']);self.assertIsNone(c['place_z']);self.assertEqual(grid.cell('C2')['pick_z'],-150)
        for field in ('pick_z','place_z'):
            with self.assertRaises(ValueError):grid.target('J5',field)
        with self.assertRaises(ValueError):assembly.transfer_plan('C2','J5')
        self.assertEqual(store.cells['J5']['pick_z'],-150)
    def test_overlap(self):
        d=holders.defaults();d['holders']=[self.h('D3'),{'id':'atom','type':'atom','anchor':'C2','rotation':0}]
        with self.assertRaises(ValueError):holders.validate(d)
    def test_cannot_offset_or_rotate_reference(self):
        for values in ({'rotation':90},{'offset':[1,0]},{'corrections':{'C':{'pick':[1,0]}}}):
            d=holders.defaults();d['holders']=[dict(self.h(),**values)]
            with self.assertRaises(ValueError):holders.validate(d)
    def test_legacy_template_schema_unchanged(self):
        d=holders.defaults();self.assertEqual(set(d['templates']),{'glass','atom','battery'});holders.validate(d)
    def test_blocked_reference_remains_blocked(self):
        store.cells['A1']={'blocked':True};holders.data['holders']=[self.h('A1')]
        self.assertTrue(grid.cell('A1')['blocked'])
        with self.assertRaises(ValueError):grid.target('A1')
if __name__=='__main__':unittest.main()
