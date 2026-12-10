"""Regression tests for preset previews and non-destructive legacy editing."""
import unittest, copy
from unittest.mock import patch
from workspace import holders,grid,store

class SharedEditorTests(unittest.TestCase):
    def setUp(self):
        for obj,values in [(holders.data,holders.defaults()),(store.cells,{'I3':{'pick_z':-150.21,'place_z':-150.21,'dx':1.2,'dy':-.5},'C2':{'pick_z':-151.1,'dx':.7,'dy':-.2}})]:
            p=patch.dict(obj,values,clear=True);p.start();self.addCleanup(p.stop)
        p=patch.dict(store.config,{'assembly_z_glass':-151.1,'safe_z':-50});p.start();self.addCleanup(p.stop)
        holders.data['legacy_enabled']=False
        holders.data['holders']=[{'type':'glass','anchor':'I3','rotation':0,'id':'glass','offset':[0,0],'corrections':{}}]
    def test_candidates_visible_and_executable_after_save(self):
        d=grid.cell('I3');self.assertEqual(d['candidate_pick_z'],-151.1);self.assertEqual(d['candidate_place_z'],-151.1);self.assertEqual(d['pick_z'],-151.1)
        self.assertEqual(grid.target('I3','pick_z')['z'],-151.1)
    def test_old_covered_configuration_is_retained_and_separate(self):
        before=copy.deepcopy(store.cells);d=grid.cell('I3');self.assertEqual(d['legacy_config']['dx'],1.2);self.assertEqual(d['legacy_config']['pick_z'],-150.21)
        self.assertEqual(d['dx'],0);self.assertEqual(store.cells,before)
    def test_hidden_legacy_is_editable_without_reactivation(self):
        d=grid.cell('C2');self.assertTrue(d['legacy_hidden']);self.assertEqual(d['legacy_config']['pick_z'],-151.1)
        with patch.object(grid,'save'):grid.update_cells(['C2'],{'place_z':-151.1})
        self.assertIsNone(grid.cell('C2')['place_z']);self.assertEqual(store.cells['C2']['dx'],.7)
        holders.data['legacy_enabled']=True;self.assertEqual(grid.cell('C2')['place_z'],-151.1)
    def test_verified_template_enables_all_pockets(self):
        holders.data['templates']['glass']['verified']=True
        for n in ('I3','J3','I4','J4'):self.assertEqual(grid.target(n,'pick_z')['z'],-151.1)
