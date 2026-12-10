import copy, unittest
from unittest.mock import patch
from workspace import holders,grid,store,assembly

class HolderTests(unittest.TestCase):
    def setUp(self):
        self.old=holders.snapshot();self.cfg=copy.deepcopy(store.config);self.cells=copy.deepcopy(store.cells)
        holders.data.clear();holders.data.update(holders.defaults())
        store.config.update(grid_calibration_mode="global",grid_calibration=None,grid_pitch=42.,grid_x_row1=401.,grid_y_colA=-189.,assembly_z_glass=-151.1)
    def tearDown(self):
        holders.data.clear();holders.data.update(self.old);store.config.clear();store.config.update(self.cfg);store.cells.clear();store.cells.update(self.cells)
    def h(self,anchor='C2',rotation=0,kind='atom',id='test'):
        return {'id':id,'anchor':anchor,'rotation':rotation,'type':kind,'offset':[0,0],'corrections':{}}
    def put(self,h,verified=False):
        holders.data['holders'].append(h);holders.data['templates'][h['type']]['verified']=verified
    def test_atom_geometry(self):
        h=self.h();self.put(h,True)
        self.assertEqual(holders.pocket_cell(h,'TL'),'C3')
        base=grid.base_xy('C3');p=holders.point(h,'TL','pick')
        self.assertAlmostEqual(p[0]-base[0],.125);self.assertAlmostEqual(p[1]-base[1],.125)
    def test_rotation(self):
        h=self.h(rotation=90);self.put(h,True)
        self.assertEqual(holders.pocket_cell(h,'TL'),'D3')
        self.assertEqual(holders.pocket_cell(h,'BR'),'C2')
        holders.data['templates']['atom']['pockets']['TL']['pick']=[-15,20]
        center=[sum(grid.base_xy(n)[i] for n in holders.footprint(h))/4 for i in range(2)]
        p=holders.point(h,'TL','pick');self.assertEqual(p,[center[0]-15,center[1]+20])
    def test_separate_targets(self):
        h=self.h();self.put(h,True);t=holders.data['templates']['atom'];t['pockets']['BL']['place']=[-18,-20];h['offset']=[1,2]
        a=grid.target('C2','pick_z');b=grid.target('C2','place_z')
        self.assertNotEqual(a['xy'],b['xy']);self.assertEqual(b['xy'],holders.point(h,'BL','place'));self.assertEqual(b['z'],-151.1)
    def test_saved_presets_work_without_verification_checkbox(self):
        h=self.h();self.put(h);self.assertIsNotNone(grid.cell('C2')['pick_z']);self.assertEqual(grid.target('C2','pick_z')['xy'],holders.point(h,'BL','pick'))
    def test_blocked_cell_remains_blocked(self):
        store.cells['A1']={'blocked':True};self.put(self.h('A1'),True);self.assertTrue(grid.cell('A1')['blocked'])
        with self.assertRaises(ValueError):grid.target('A1','pick_z')
        holders.validate(holders.snapshot())
    def test_overlap_and_bounds(self):
        d=holders.defaults();d['holders']=[self.h(),self.h('D2',id='other')]
        with self.assertRaises(ValueError):holders.validate(d)
        d['holders']=[self.h('J5')]
        with self.assertRaises(ValueError):holders.validate(d)
    def test_preserve_legacy(self):
        store.cells['C2']={'pick_z':-150,'dx':1.2};before=copy.deepcopy(store.cells);self.put(self.h(),True)
        with self.assertRaises(ValueError):grid.update_cells(['C2'],{'pick_z':-149})
        self.assertEqual(store.cells,before);holders.data['holders']=[];self.assertEqual(grid.cell('C2')['pick_z'],-150)
    def test_holder_mode_disables_uncovered_legacy(self):
        store.cells["C2"]={"pick_z":-151.1};holders.data["legacy_enabled"]=False
        self.assertIsNone(grid.cell("C2")["pick_z"]);self.assertEqual(store.cells["C2"]["pick_z"],-151.1)
        holders.data["legacy_enabled"]=True;self.assertEqual(grid.cell("C2")["pick_z"],-151.1)
    def test_dynamic_height(self):
        self.put(self.h(kind='glass'),True);self.assertEqual(grid.target('C2','pick_z')['z'],-151.1);store.config['assembly_z_glass']=-152
        self.assertEqual(grid.target('C2','pick_z')['z'],-152)
    def test_calibrated_axis_transform(self):
        store.config['grid_calibration']={'origin':[400,-190],'column':[.2,42.2],'row':[-41.7,.1]}
        h=self.h();self.put(h,True);x=holders.point(h,'TL','pick');base=grid.base_xy('C3')
        self.assertLess(abs(x[0]-base[0]),.3);self.assertLess(abs(x[1]-base[1]),.3)
    def test_persistence_revision(self):
        d=holders.defaults();d['holders']=[self.h()];
        with patch.object(store,'save') as save:
            got=holders.replace(d);self.assertEqual(got['revision'],1);save.assert_called_once()
            with self.assertRaises(ValueError):holders.replace(d)
    def test_prevalidation(self):
        self.put(self.h(),True);self.put(self.h('E2',id='b',kind='glass'),False)
        holders.data['templates']['glass']['place']['preset']='none'
        with self.assertRaises(ValueError):assembly.transfer_plan('C2','E2')

if __name__=='__main__':unittest.main()
