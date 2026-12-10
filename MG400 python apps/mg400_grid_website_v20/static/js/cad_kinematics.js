// Visual-only MG400 parallelogram approximation, STEP frame in mm, CAD reference pose J2=J3=0 inferred.
export const rad=d=>d*Math.PI/180;
export const add=(a,b)=>a.map((v,i)=>v+b[i]);
export const sub=(a,b)=>a.map((v,i)=>v-b[i]);
export function ry(p,a){return [p[0]*Math.cos(a)+p[2]*Math.sin(a),p[1],-p[0]*Math.sin(a)+p[2]*Math.cos(a)];}
export function rz(p,a){return [p[0]*Math.cos(a)-p[1]*Math.sin(a),p[0]*Math.sin(a)+p[1]*Math.cos(a),p[2]];}
export function transforms(j){const [j1,j2,j3]=j.map(rad),a=-j2,b=-j3,A=[.471,0,250.5],B=[-38.5,0,228],C=[4.5,0,228],lower=sub(ry([0,0,175],a),[0,0,175]),upper=sub(ry([-175,0,0],b),[-175,0,0]),crank=sub(ry(sub(C,B),b),sub(C,B));
 const zero=[0,0,0],rot=(pivot,angle,shift=zero)=>({angle,translation:add(sub(pivot,ry(pivot,angle)),shift)}),translate=translation=>({angle:0,translation});
 return {yaw:Math.PI+j1,flange:add([-279.5,0,349],add(lower,upper)),forName(n){if(n.startsWith('2204132100'))return {...translate(zero),fixed:true};if(n.startsWith('2205006400'))return rot(A,a);if(n.startsWith('2205006300'))return rot(B,a);if(n.startsWith('2205006600')||n.startsWith('2205006700'))return translate(lower);if(n.startsWith('2205006900'))return rot([-38.5,0,403],b,lower);if(n.startsWith('2204159500'))return rot(B,b);if(n.startsWith('=>[0:1:1:11]')||n.startsWith('=>[0:1:1:12]'))return rot(C,a,crank);if(n.startsWith('2205007000'))return rot([-67.425,0,437.471],b,lower);if(n.startsWith('2205006800')||n.startsWith('J4_MOTOR')||n.startsWith('2206058300'))return translate(add(lower,upper));return translate(zero);}};
}

// Visual-only extension: preserve flange XY; terminate at measured TCP Z.
// Never join the two points diagonally or imply measured tool geometry.
export function toolExtension(flange,tcp){
 if(!Array.isArray(flange)||!Array.isArray(tcp)||flange.length<3||tcp.length<3||![...flange.slice(0,3),...tcp.slice(0,3)].every(Number.isFinite))return null;
 const length=flange[2]-tcp[2];if(length<=0.01)return null;
 return {center:[flange[0],flange[1],(flange[2]+tcp[2])/2],length,end:[flange[0],flange[1],tcp[2]]};
}
