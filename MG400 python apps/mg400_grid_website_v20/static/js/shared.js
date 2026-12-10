export const $=id=>document.getElementById(id);
export const app={cells:[],config:{},state:{online:false,runtime:{}},selected:null,selectedSet:new Set(),source:null,dest:null,selecting:'source',pending:false,tab:'operation'};
let noticeTimer;
export function notice(text,bad=false){const n=$('notice');n.textContent=text;n.className=bad?'bad':'';n.hidden=false;clearTimeout(noticeTimer);noticeTimer=setTimeout(()=>n.hidden=true,bad?10000:4000);}
export async function api(url,body){const r=await fetch(url,body===undefined?{cache:'no-store'}:{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(body)});const d=await r.json();if(!r.ok||d.ok===false)throw Error(d.error||JSON.stringify(d));return d;}
export function ready(ignoreLayoutDraft=false){const s=app.state,r=s.runtime;return s.idle_verified===true&&!r.busy&&!r.stopping&&!r.speed_applying&&!r.recovery&&!app.pending&&!app.speedPending&&(ignoreLayoutDraft||!app.layoutDirty);}
export function findCell(n){return app.cells.find(c=>c.name===n);}
export function valid(n,k){const c=findCell(n);return !!c&&!c.blocked&&(!k||c[k]!=null&&c[k]<=app.config.safe_z);}
export function el(tag,txt,cls){const e=document.createElement(tag);if(txt!=null)e.textContent=txt;if(cls)e.className=cls;return e;}
export function tab(name){app.tab=name;document.querySelectorAll('.tab').forEach(e=>e.classList.toggle('active',e.id===name));document.querySelectorAll('nav button').forEach(e=>e.classList.toggle('active',e.dataset.tab===name));window.scrollTo(0,0);document.dispatchEvent(new CustomEvent('tabChanged',{detail:name}));}
export async function command(url,body={}){if(app.pending)return;app.pending=true;document.dispatchEvent(new Event('refreshUI'));try{await api(url,body);notice('Operation accepted');await poll();}catch(e){notice(e.message,true);}finally{app.pending=false;document.dispatchEvent(new Event('refreshUI'));}}
export async function poll(){try{app.state=await api('/api/state');}catch(e){app.state={online:false,error:'Server connection lost',runtime:{}};}document.dispatchEvent(new Event('refreshUI'));}
export async function reload(){app.config=await api('/api/config');app.holders=await api('/api/holders');app.cells=await api('/api/grid');document.dispatchEvent(new Event('dataChanged'));document.dispatchEvent(new Event('refreshUI'));}
