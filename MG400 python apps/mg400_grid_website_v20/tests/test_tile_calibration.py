import copy,math,unittest
from unittest.mock import patch
from workspace import grid,holders,store,tile_calibration as tiles

class TileCalibrationTests(unittest.TestCase):
    def setUp(self):
        for obj,changes,clear in [(store.config,{'grid_calibration_mode':'global','grid_calibration':None,'tile_calibration':None,'grid_pitch':42.,'grid_x_row1':401.,'grid_y_colA':-189.,'safe_z':-50.,'assembly_z_glass':-151.1},False),(holders.data,holders.defaults(),True),(store.cells,{},True)]:
            p=patch.dict(obj,changes,clear=clear);p.start();self.addCleanup(p.stop)
        self.points={}
        self.transforms={}
        for i,(k,pair) in enumerate(tiles.TILES.items()):
            a=.2*i;b=42+.1*i;o=[400+i*1.1,-190+i*.4]
            self.transforms[k]=(o,[a,b],[-b,a])
            for n in pair:self.points[n]=self.expected(n)
    def expected(self,n):
        c,r=grid.indices(n);o,u,v=self.transforms[tiles.tile_id(c,r)]
        return [o[i]+c*u[i]+r*v[i] for i in range(2)]
    def activate(self):
        cal=grid.calibration_fit(self.points,'tiles')
        with patch.object(grid,'save'):grid.apply_calibration(cal,'tiles')
        return cal
    def test_all_50_cells(self):
        self.activate()
        for n in grid.NAMES:
            self.assertLess(math.dist(self.expected(n),grid.base_xy(n)),1e-8,n)
    def test_anchors_exact(self):
        self.activate()
        for n,p in self.points.items():self.assertLess(math.dist(grid.base_xy(n),p),1e-8)
    def test_missing_and_invalid_points(self):
        for update in ({'F4':None},{'F4':[float('nan'),0]},{'F4':[1,1]},{'F4':self.points['J5']}):
            with self.assertRaises(ValueError):grid.calibration_fit(dict(self.points,**update),'tiles')
    def test_preserve_global_and_switch(self):
        global_fit=grid.fit({n:self.points[n] for n in grid.REFS})
        store.config['grid_calibration']=copy.deepcopy(global_fit)
        cal=self.activate();self.assertEqual(store.config['grid_calibration'],global_fit)
        with patch.object(grid,'save'):grid.apply_calibration(global_fit)
        self.assertEqual(store.config['tile_calibration'],cal);self.assertEqual(store.config['grid_calibration_mode'],'global')
        with patch.object(grid,'save'):grid.apply_calibration(None)
        self.assertEqual(grid.base_xy('A2'),[359.,-189.]);self.assertEqual(store.config['tile_calibration'],cal)
    def test_rigid_holder_across_both_seams(self):
        self.activate();h={'id':'h','anchor':'E3','type':'atom','rotation':90,'offset':[0,0],'corrections':{}};holders.data['holders']=[h]
        pts={p:holders.point(h,p,'pick') for p in holders.POCKETS}
        for a,b in [('TL','TR'),('TL','BL'),('TR','BR'),('BL','BR')]:self.assertAlmostEqual(math.dist(pts[a],pts[b]),41.75,delta=.002)
        self.assertAlmostEqual(math.dist(pts['TL'],pts['BR']),41.75*math.sqrt(2),delta=.002)
    def test_calibration_reference_uses_tile_transform(self):
        self.activate();holders.data['holders']=[{'id':'cal','anchor':'F4','type':'calibration','rotation':0}]
        self.assertEqual(grid.target('F4')['xy'],[round(x,3) for x in self.points['F4']]);self.assertIsNone(grid.cell('F4')['pick_z'])
    def test_real_holdout_points(self):
        # F4 synthetic ONLY in this test: the other three tiles are independent.
        self.points={'A2':[355.698,-189.459],'J2':[355.451,189.966],'A5':[230.040,-190.973],'J5':[230.270,191.252],'E3':[315.25,-21.29],'F3':[315.17,21.58],'E4':[272.41,-21.24],'F4':[272.,21.]}
        self.activate()
        for n,actual,limit in [('D3',[314.74,-63.49],.30),('G3',[314.78,63.92],.36),('E2',[356.82,-21.20],.61)]:self.assertLess(math.dist(grid.base_xy(n),actual),limit)
    def test_does_not_change_legacy_data(self):
        store.cells['D3']={'pick_z':-150.,'dx':.3};before=copy.deepcopy(store.cells);self.activate()
        self.assertEqual(store.cells,before);self.assertAlmostEqual(grid.xy('D3')[0],grid.base_xy('D3')[0]+.3,delta=.001)

if __name__=='__main__':unittest.main()
