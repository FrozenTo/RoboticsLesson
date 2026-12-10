import fs from 'node:fs';
import assert from 'node:assert/strict';
const src=fs.readFileSync(new URL('../static/js/cad_kinematics.js',import.meta.url),'utf8');
const {transforms,ry,add}=await import('data:text/javascript;base64,'+Buffer.from(src).toString('base64'));
for(const j of [[30,40,50,20],[-20,65,20,10],[0,0,0,0]]){
 const t=transforms(j),pt=(n,p)=>{const a=t.forName(n);return add(ry(p,a.angle),a.translation)};
 for(const [a,b,p] of [['2205006400','2205006600',[.471,0,425.5]],['2205006300','2205006600',[-38.5,0,403]],['2205006600','2205007000',[-67.425,0,437.471]],['2205007000','2205006800',[-242.425,0,437.471]],['2205006900','2205006800',[-213.5,0,403]],['2204159500','=>[0:1:1:12]',[4.5,0,228]]])assert(Math.hypot(...pt(a,p).map((x,i)=>x-pt(b,p)[i]))<1e-7,a+' '+b);
}
console.log('CAD linkage checks passed');
