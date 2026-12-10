import fs from 'node:fs';
import assert from 'node:assert/strict';
const src=fs.readFileSync(new URL('../static/js/cad_kinematics.js',import.meta.url),'utf8');
const {toolExtension,transforms,rz}=await import('data:text/javascript;base64,'+Buffer.from(src).toString('base64'));
assert.deepEqual(toolExtension([100,20,150],[104,17,100]),{center:[100,20,125],length:50,end:[100,20,100]});
assert.equal(toolExtension([100,20,150],[100,20,151]),null);
assert.equal(toolExtension(null,[100,20,150]),null);
assert.equal(toolExtension([NaN,20,150],[100,20,100]),null);
assert.equal(toolExtension([100,20,150],[100,20,150]),null);
for(const joints of [[0,0,0,0],[30,40,50,20],[-20,65,20,10]]){const t=transforms(joints),f=rz(t.flange,t.yaw),p=[f[0]+4.5,f[1]-2,f[2]-55],e=toolExtension(f,p);assert.deepEqual(e.end,[f[0],f[1],p[2]]);assert.equal(e.length,55);assert.equal(e.center[2]+e.length/2,f[2]);}
console.log('Vertical tool extension checks passed');
