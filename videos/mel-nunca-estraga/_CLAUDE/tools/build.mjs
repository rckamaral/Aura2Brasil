// Gera project.json (B3, 9:16) do vídeo "O mel que nunca estraga". Rodar: node build.mjs
import fs from 'node:fs';
const base='/home/user/Aura2Brasil/videos/mel-nunca-estraga/_CLAUDE';
const proj=`${base}/proj`;
const T=JSON.parse(fs.readFileSync(`${base}/audio/timings.json`,'utf8'));
const W=JSON.parse(fs.readFileSync(`${base}/audio/words.json`,'utf8'));
fs.copyFileSync(`${base}/audio/narration.wav`,`${proj}/narration.wav`);
const LIB='/home/user/Aura2Brasil/.claude/skills/directing-stickman-videos/assets/b-audio-library/audio';

// ---- legendas curtas (até 4 palavras, quebra em pontuação)
const caps=[];let cur=[];
const flush=()=>{if(!cur.length)return;caps.push({start:cur[0].start,end:cur[cur.length-1].end,text:cur.map(w=>w.word).join(' ')});cur=[];};
const MAXC=18;
for(const w of W){
  const joined=[...cur,w].map(x=>x.word).join(' ');
  if(cur.length&&joined.length>MAXC)flush();
  cur.push(w);
  const punct=/[.?!:,…]$/.test(w.word);
  if(cur.length>=3||(punct&&cur.length>=2))flush();
}
flush();
for(let i=0;i<caps.length-1;i++){caps[i].end=Math.min(caps[i+1].start-0.02,caps[i].end+0.35);}

const WHITE='#f2f4f5',GRAY='#8a8f95',DARK='#3a3d42',MID='#5b5f66',HONEY='#f1e2b4';
let n=0;const id=(p)=>`${p}${++n}`;
const mv=(role,reason)=>({role,reason});
const K=(...a)=>a.map(([t,o])=>({t,...o}));

function person(x,y,idp,keys,reason){ // silhueta sem rosto
  return {type:'group',id:id(idp),motion:mv('actor',reason),x,y,pivotX:35,pivotY:170,keys,children:[
    {type:'rect',x:5,y:70,w:60,h:100,radius:26,fill:GRAY},
    {type:'rect',x:-8,y:80,w:22,h:78,radius:11,fill:MID},
    {type:'rect',x:56,y:80,w:22,h:78,radius:11,fill:MID},
    {type:'rect',x:12,y:160,w:20,h:70,radius:10,fill:DARK},
    {type:'rect',x:38,y:160,w:20,h:70,radius:10,fill:DARK},
    {type:'ellipse',x:8,y:0,w:54,h:54,fill:WHITE}]};
}
function jar(x,y,s,idp,keys,reason,honey=HONEY){
  return {type:'group',id:id(idp),motion:mv('prop',reason),x,y,pivotX:60,pivotY:150,scaleX:s,scaleY:s,keys,children:[
    {type:'rect',x:35,y:0,w:50,h:26,radius:8,fill:DARK},
    {type:'rect',x:10,y:20,w:100,h:130,radius:34,fill:GRAY},
    {type:'rect',x:20,y:46,w:80,h:96,radius:26,fill:honey},
    {type:'ellipse',x:28,y:56,w:14,h:50,fill:WHITE}]};
}
const floor=(y)=>({type:'rect',x:0,y,w:720,h:6,radius:3,fill:MID});

const shots=[];
const dur=T.shots.map(s=>s.end-s.start);
const S=(i,layers)=>shots.push({start:T.shots[i].start,end:T.shots[i].end,layers});

// ---------- 1. tumba
n=0;
S(0,[
  {type:'rect',x:0,y:760,w:720,h:6,radius:3,fill:MID},
  {type:'ellipse',id:id('glow'),motion:mv('information','O brilho dentro da tumba cresce quando a porta abre'),x:150,y:300,w:420,h:420,fill:'#d9d2b8',alpha:0,keys:K([0,{alpha:0}],[2.6,{alpha:0}],[3.6,{alpha:0.35}],[6,{alpha:0.28}],[8,{alpha:0.42}],[10,{alpha:0.3}])},
  jar(210,610,1,'jarA',K([0,{alpha:0}],[3.2,{alpha:0}],[3.9,{alpha:1}],[6,{y:610}],[7.2,{y:600}],[8.4,{y:610}]),'O jarro aparece e brilha no escuro'),
  jar(330,610,1,'jarB',K([0,{alpha:0}],[4.0,{alpha:0}],[4.7,{alpha:1}],[6.4,{y:610}],[7.6,{y:600}],[8.8,{y:610}]),'O segundo jarro aparece'),
  jar(450,610,1,'jarC',K([0,{alpha:0}],[4.8,{alpha:0}],[5.5,{alpha:1}],[6.8,{y:610}],[8,{y:600}],[9.2,{y:610}]),'O terceiro jarro aparece'),
  {type:'group',id:id('portaE'),motion:mv('prop','A porta de pedra se abre para a esquerda e revela a tumba'),x:60,y:230,pivotX:0,pivotY:0,keys:K([0,{scaleX:1}],[0.4,{scaleX:1}],[2.6,{scaleX:0.12}]),children:[{type:'rect',x:0,y:0,w:270,h:530,radius:10,fill:DARK}]},
  {type:'group',id:id('portaD'),motion:mv('prop','A porta de pedra se abre para a direita e revela a tumba'),x:330,y:230,pivotX:270,pivotY:0,keys:K([0,{scaleX:1}],[0.4,{scaleX:1}],[2.6,{scaleX:0.12}]),children:[{type:'rect',x:0,y:0,w:270,h:530,radius:10,fill:MID}]},
  person(70,530,'arq',K([0,{alpha:0}],[1.2,{alpha:1}],[3.5,{angle:0}],[5,{angle:0.12}],[7,{angle:0.04}],[9,{angle:0.14}],[10.2,{angle:0.02}]),'O arqueólogo entra e se inclina para olhar os jarros'),
]);
// ---------- 2. água
n=100;
S(1,[
  floor(780),
  jar(300,560,1.6,'jarG',K([0,{alpha:0,y:600}],[0.6,{alpha:1}],[1.4,{y:560}],[4,{y:560}],[5,{y:555}],[6,{y:560}]),'O jarro grande aparece no centro'),
  ...[0,1,2].map(k=>({type:'ellipse',id:id('gota'),motion:mv('information','A gota de água sai do mel e some'),x:330+k*46,y:560,w:26,h:38,fill:WHITE,alpha:0,keys:K([0,{alpha:0}],[1.6+k*0.5,{alpha:0,y:560}],[2.2+k*0.5,{alpha:1}],[4.4+k*0.5,{alpha:0,y:380}])})),
  {type:'text',id:id('rotulo'),text:'POUCA ÁGUA',x:210,y:300,size:48,bold:true,alpha:0,keys:K([0,{alpha:0}],[2,{alpha:0}],[2.6,{alpha:1}],[6,{alpha:1}])},
  {type:'group',id:id('bact'),motion:mv('actor','A bactéria entra, perde a água e murcha'),x:520,y:620,pivotX:40,pivotY:40,scaleX:1,scaleY:1,alpha:0,keys:K([0,{alpha:0}],[5.6,{alpha:0,x:540}],[6.4,{alpha:1}],[8,{x:500,scaleX:1,scaleY:1}],[9.4,{scaleX:0.4,scaleY:0.4,alpha:0.9}],[10.8,{scaleX:0.2,scaleY:0.2,alpha:0}]),children:[
    {type:'ellipse',x:0,y:0,w:80,h:80,fill:GRAY},{type:'ellipse',x:22,y:24,w:12,h:12,fill:DARK},{type:'ellipse',x:46,y:24,w:12,h:12,fill:DARK},{type:'rect',x:26,y:52,w:28,h:6,radius:3,fill:DARK}]},
]);
// ---------- 3. ácido
n=200;
S(2,[
  floor(780),
  jar(120,560,1.4,'jarH',K([0,{y:560}],[3,{y:552}],[6,{y:560}]),'O jarro treme levemente com o ácido'),
  {type:'rect',id:id('escala'),motion:mv('information','A escala de acidez aparece'),x:330,y:520,w:280,h:36,radius:18,fill:MID,alpha:0,keys:K([0,{alpha:0}],[0.8,{alpha:1}])},
  {type:'rect',id:id('zona'),motion:mv('information','A zona ácida da escala acende'),x:330,y:520,w:110,h:36,radius:18,fill:WHITE,alpha:0,keys:K([0,{alpha:0}],[2.2,{alpha:0}],[3,{alpha:1}],[6.5,{alpha:1}])},
  {type:'group',id:id('ponteiro'),motion:mv('information','O ponteiro corre até o lado ácido'),x:540,y:470,keys:K([0,{alpha:0,x:540}],[1,{alpha:1,x:540}],[3,{x:350}],[6.5,{x:360}]),children:[
    {type:'path',commands:[['M',0,0],['L',36,0],['L',18,38],['Z']],fill:WHITE,stroke:'none',lineWidth:1}]},
  {type:'text',id:id('acido'),text:'ÁCIDO',x:420,y:410,size:48,bold:true,alpha:0,keys:K([0,{alpha:0}],[3,{alpha:0}],[3.6,{alpha:1}])},
  {type:'group',id:id('bact'),motion:mv('actor','O micróbio tenta chegar ao jarro e recua'),x:540,y:660,alpha:0,keys:K([0,{x:540,alpha:0}],[1.2,{x:540,alpha:1}],[3.4,{x:330}],[4.2,{x:430}],[5.8,{x:540,alpha:0.3}]),children:[
    {type:'ellipse',x:0,y:0,w:70,h:70,fill:GRAY},{type:'ellipse',x:18,y:20,w:11,h:11,fill:DARK},{type:'ellipse',x:40,y:20,w:11,h:11,fill:DARK}]},
]);
// ---------- 4. abelha
n=300;
S(3,[
  floor(780),
  jar(290,560,1.5,'jarI',K([0,{y:560}],[4,{y:556}],[8,{y:560}]),'O jarro permanece no centro enquanto a abelha trabalha'),
  {type:'group',id:id('abelha'),motion:mv('actor','A abelha voa até o jarro e solta a enzima'),x:520,y:240,pivotX:50,pivotY:30,alpha:0,keys:K([0,{x:520,y:200,alpha:0}],[0.8,{alpha:1}],[2,{x:430,y:300}],[3.4,{x:380,y:380}],[4.4,{x:380,y:380}],[6,{x:440,y:300}],[8,{x:500,y:240}]),children:[
    {type:'ellipse',x:0,y:10,w:90,h:56,fill:WHITE},{type:'rect',x:26,y:10,w:12,h:56,fill:DARK},{type:'rect',x:50,y:10,w:12,h:56,fill:DARK},
    {type:'ellipse',x:14,y:-22,w:44,h:34,fill:GRAY,alpha:0.85},{type:'ellipse',x:50,y:-22,w:44,h:34,fill:GRAY,alpha:0.85}]},
  {type:'ellipse',id:id('onda'),motion:mv('information','O anel de peróxido cresce a partir do mel'),x:300,y:500,w:100,h:100,fill:'none',stroke:WHITE,lineWidth:6,alpha:0,scaleX:0.3,scaleY:0.3,keys:K([0,{alpha:0}],[3.8,{alpha:0,scaleX:0.3,scaleY:0.3}],[4.6,{alpha:0.9,scaleX:1}],[7.4,{alpha:0,scaleX:2.6,scaleY:2.6}]).map(k=>({...k,scaleY:k.scaleX}))},
  {type:'text',id:id('h2o2'),text:'H2O2',x:300,y:830,size:56,bold:true,alpha:0,keys:K([0,{alpha:0}],[4.4,{alpha:0}],[5,{alpha:1}])},
  {type:'ellipse',id:id('germe'),motion:mv('actor','O germe é empurrado para longe pelo anel'),x:540,y:620,w:46,h:46,fill:GRAY,keys:K([0,{x:500}],[4.6,{x:500}],[7.2,{x:580}])},
]);
// ---------- 5. endurece e aquece
n=400;
S(4,[
  floor(780),
  jar(290,560,1.5,'jarJ',K([0,{y:560}],[3,{y:556}],[7,{y:560}]),'O jarro com mel endurecido'),
  {type:'rect',id:id('cristal'),motion:mv('information','O mel endurecido amolece quando o calor chega'),x:290,y:554,w:120,h:144,radius:39,fill:GRAY,alpha:0.9,keys:K([0,{alpha:0.9}],[2.6,{alpha:0.9}],[5.2,{alpha:0}])},
  ...[0,1,2].map(k=>({type:'path',id:id('calor'),motion:mv('information','As ondas de calor sobem sob o jarro'),commands:[['M',0,0],['Q',14,-26,0,-52],['Q',-14,-78,0,-104]],stroke:WHITE,fill:'none',lineWidth:6,x:310+k*60,y:880,alpha:0,keys:K([0,{alpha:0}],[1.6+k*0.4,{alpha:0,y:880}],[2.4+k*0.4,{alpha:0.9}],[5.6,{alpha:0.6,y:850}])})),
  {type:'ellipse',id:id('gotaM'),motion:mv('information','Uma gota de mel escorre, mostrando que voltou ao normal'),x:335,y:560,w:30,h:46,fill:HONEY,alpha:0,keys:K([0,{alpha:0}],[5,{alpha:0,y:640}],[5.4,{alpha:1}],[7.2,{y:860,alpha:1}])},
]);
// ---------- 6. armário
n=500;
S(5,[
  floor(860),
  {type:'rect',x:300,y:300,w:300,h:560,radius:12,fill:DARK},
  {type:'rect',x:318,y:320,w:264,h:520,radius:8,fill:'#2a2d31'},
  jar(400,700,1.3,'jarK',K([0,{alpha:0}],[2,{alpha:0}],[2.8,{alpha:1}],[6,{y:700}],[7,{y:690}],[8,{y:700}]),'O jarro esquecido aparece no fundo do armário'),
  {type:'rect',id:id('portaArm'),motion:mv('prop','A porta do armário abre e revela o pote'),x:318,y:320,w:264,h:520,radius:8,fill:MID,keys:K([0,{scaleX:1}],[0.8,{scaleX:1}],[2.4,{scaleX:0.12}]).map(k=>({...k,x:318}))},
  person(120,650,'moradora',K([0,{angle:0}],[2.6,{angle:0.1}],[5,{angle:-0.06}],[7,{angle:0.12}],[9,{angle:0}]),'A pessoa espia o armário e fica aliviada'),
  {type:'ellipse',id:id('brilho'),motion:mv('information','O brilho confirma que o mel está ótimo'),x:340,y:560,w:240,h:240,fill:'#d9d2b8',alpha:0,keys:K([0,{alpha:0}],[3,{alpha:0}],[4,{alpha:0.3}],[6,{alpha:0.15}],[8,{alpha:0.35}])},
]);


const INTENT=["A porta abre no alto e os jarros brilham no centro, longe da faixa das legendas.", "O jarro grande fica no centro e as gotas sobem enquanto a bactéria murcha à direita.", "A escala de acidez ocupa a faixa do meio e o micróbio recua para a direita do jarro.", "A abelha chega por cima do jarro e o anel de peróxido cresce empurrando o germe.", "O jarro endurecido amolece com as ondas de calor e a gota cai dentro da área segura.", "O armário abre à direita e a pessoa espia da esquerda, ambos acima das legendas."];
const F=1280/720;
const numKeys=['x','y','w','h','pivotX','pivotY','size','lineWidth','radius'];
function scaleLayer(l,sid,ctr){
  if(!l.id) l.id=`${sid}-l${++ctr.n}`;
  for(const k of numKeys) if(typeof l[k]==='number') l[k]*=F;
  if(l.commands) l.commands=l.commands.map(c=>[c[0],...c.slice(1).map(v=>v*F)]);
  if(l.keys) l.keys=l.keys.map(k=>{const o={...k};for(const q of ['x','y']) if(typeof o[q]==='number') o[q]*=F;return o;});
  if(l.children) l.children.forEach((c,i)=>{ if(!c.id) c.id=`${l.id}-c${i}`; scaleLayer(c,sid,ctr);});
}
shots.forEach((sh,i)=>{
  const sid=`s${i+1}`;const ctr={n:0};
  sh.id=sid;
  sh.layers.forEach(l=>scaleLayer(l,sid,ctr));
  const bg=sh.layers.filter(l=>l.type==='rect'&&l.h<=6*F+0.1&&l.w>=700*F-1).map(l=>l.id);
  const top=sh.layers.filter(l=>!bg.includes(l.id)).map(l=>l.id);
  sh.portrait={intent:INTENT[i],background_ids:bg,regions:[{id:`${sid}-cena`,role:'information',layer_ids:top,region:{x:78,y:184,w:1046,h:1494},intent:INTENT[i]}]};
});

const project={
  version:1,style:'B3',captionProfile:'sample-v2',languageFallback:true,width:720,height:1280,fps:30,
  voice:{path:'narration.wav',lead:0,tail:0},
  captions:caps,shots,
  sfx:[
    {time:0.4,kind:'file',path:`${LIB}/rubberduck-general-100-2/sfx100v2_stones_01.ogg`,gain:0.5},
    {time:11.8,kind:'file',path:`${LIB}/rubberduck-water-40/bubble_02.ogg`,gain:0.4},
    {time:17.2,kind:'file',path:`${LIB}/rubberduck-water-40/bubble_01.ogg`,gain:0.35},
    {time:25.5,kind:'file',path:`${LIB}/kenney-interface/click_001.ogg`,gain:0.5},
    {time:34.2,kind:'file',path:`${LIB}/rubberduck-water-40/bubble_03.ogg`,gain:0.4},
    {time:44.3,kind:'file',path:`${LIB}/kenney-interface/drop_002.ogg`,gain:0.5},
    {time:48.0,kind:'file',path:`${LIB}/kenney-rpg/creak3.ogg`,gain:0.4}
  ],
  ambience:[{path:`${LIB}/rubberduck-general-100-2/sfx100v2_loop_ambient_01.ogg`,start:0,end:T.duration,gain:0.03,loop:true,fadeIn:1,fadeOut:1.5}],
  music:{path:`${LIB}/music/bgm-easy-lemon.mp3`,gain:0.05},
  reference_review:{author_id:'claude-session-019ZtXxq',capability:{mode:'sample_target',environment:'cloud container, 4 CPU, no GPU',limitations:['no direct playback or listening by the authoring agent']}},
  television:{enabled:true,intensity:0.37}
};
fs.writeFileSync(`${proj}/project.json`,JSON.stringify(project,null,2));
console.log('ok',caps.length,'legendas',shots.length,'cenas');
