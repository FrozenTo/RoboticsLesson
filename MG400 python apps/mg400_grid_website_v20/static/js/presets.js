import {app} from './shared.js';
const presets=kind=>[['glass','Glass',app.config.assembly_z_glass],['atom','Atom + glass',app.config.assembly_z_atom_glass],['full','Full AtomS3R',app.config[`assembly_z_full_${kind}`]]];
export function presetKey(kind,z){return z==null||z===''?'none':presets(kind).find(p=>p[2]!=null&&Math.abs(Number(z)-Number(p[2]))<.001)?.[0]||'custom';}
export function presetName(kind,z){const key=presetKey(kind,z);return key==='none'?'Not assigned':key==='custom'?`Custom (${z} mm)`:presets(kind).find(p=>p[0]===key)[1];}
export function fillPreset(select,kind,z,mixed=false){select.replaceChildren(new Option('Not assigned','none'),...presets(kind).map(p=>new Option(p[1],p[0])),new Option('Custom height','custom'));if(mixed)select.add(new Option('Mixed — keep existing','mixed'));select.value=mixed?'mixed':presetKey(kind,z);}
export function presetValue(kind,key){return key==='none'?null:presets(kind).find(p=>p[0]===key)?.[2];}
export function showHeight(select,input,hint){input.hidden=select.value!=='custom';hint.textContent=select.value==='mixed'?'Different values in selected cells':select.value==='none'?'No assignment':input.value!==''?`Z = ${input.value} mm`: 'Enter custom height';}
