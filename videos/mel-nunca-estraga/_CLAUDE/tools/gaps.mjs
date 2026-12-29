import fs from 'node:fs';
const p=JSON.parse(fs.readFileSync('../proj/project.json','utf8'));
const iv=[];
function walk(ls,anc){for(const l of ls||[]){visit(l,anc);if(l.children)walk(l.children,[...anc,l]);}}
let shot;
function visit(l){ if(!l.motion)return;
 for(const [prop,d] of [['x',2],['y',2],['angle',.02],['scaleX',.02],['scaleY',.02]]){
  const ks=(l.keys||[]).filter(k=>k[prop]!==undefined);
  for(let i=1;i<ks.length;i++){const a=ks[i-1],b=ks[i];if(Math.abs(b[prop]-a[prop])>=d)iv.push([shot.start+a.t,shot.start+b.t,l.id]);}}}
for(const s of p.shots){shot=s;walk(s.layers,[]);}
iv.sort((a,b)=>a[0]-b[0]);let end=0;
for(const [a,b,id] of iv){if(a-end>2.5)console.log('GAP',end.toFixed(2),'->',a.toFixed(2));end=Math.max(end,b);}
if(p.shots.at(-1).end-end>2.5)console.log('GAP end',end.toFixed(2),'->',p.shots.at(-1).end.toFixed(2));
console.log('done');
