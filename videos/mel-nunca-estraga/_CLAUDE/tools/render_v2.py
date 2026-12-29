#!/usr/bin/env python3
"""Anima as 8 imagens (cenas/) e monta o vídeo v02 (voz + legendas + música + sfx).
Uso: python3 render_v2.py [segundos_max]   (segundos_max opcional, para teste)"""
import json, math, random, subprocess, sys, os
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont

ROOT='/home/user/Aura2Brasil/videos/mel-nunca-estraga'
LIB='/home/user/Aura2Brasil/.claude/skills/directing-stickman-videos/assets/b-audio-library/audio'
FONT='/home/user/Aura2Brasil/.claude/skills/directing-stickman-videos/assets/fonts/Poppins-ExtraBold.ttf'
W,H,FPS=720,1280,30
DUR=json.load(open(f'{ROOT}/_CLAUDE/audio/timings.json'))['duration']
LIMIT=float(sys.argv[1]) if len(sys.argv)>1 else DUR
caps=json.load(open(f'{ROOT}/_CLAUDE/proj/project.json'))['captions']
random.seed(7); np.random.seed(7)

# ---------- cenas: início, imagem, câmera, brilhos, partículas
A=(60,150,230)   # âmbar (BGR)
G=(90,215,255)   # dourado claro
S=[ # start, file, cam(z0,z1,c0,c1), glows, emitters, shakes
 dict(t0=0.0, f='cena1', cam=(1.0,1.25,(.5,.5),(.46,.33)),
      glows=[(.5,.33,380,A,.28,.12,.6,1.2)],
      em=[dict(r=(.25,.9,.1,.55),rate=10,v=(0,-.01),life=(4,7),size=(2,4),col=G,a=.7)],
      shakes=[(0.4,9)]),
 dict(t0=5.2, f='cena2', cam=(1.05,1.25,(.45,.35),(.40,.38)),
      glows=[(.72,.2,360,G,.14,.08,.5,0),(.21,.38,170,A,.2,.1,.9,0),(.49,.40,170,A,.2,.1,1.1,0),(.74,.39,170,A,.2,.1,.7,0)],
      em=[dict(r=(.45,.95,.05,.5),rate=14,v=(-.01,.015),life=(4,7),size=(1.5,3.5),col=G,a=.7)],shakes=[]),
 dict(t0=10.26, f='cena3', cam=(1.1,1.22,(.5,.25),(.5,.45)),
      glows=[(.49,.5,330,A,.18,.1,.8,0)],
      em=[dict(r=(.45,.53,.37,.39),rate=7,v=(0,-.07),life=(3,5),size=(4,9),col=A,a=.8,jx=.01),
          dict(r=(.1,.9,.1,.6),rate=5,v=(0,-.01),life=(4,6),size=(1.5,3),col=G,a=.5)],shakes=[]),
 dict(t0=15.6, f='cena4', cam=(1.0,1.3,(.5,.45),(.6,.47)),
      glows=[(.67,.49,210,A,.35,.2,1.2,0)],
      em=[dict(r=(.60,.74,.40,.5),rate=4,v=(0,-.02),life=(2,3),size=(2,5),col=G,a=.8)],shakes=[]),
 dict(t0=21.84, f='cena5', cam=(1.3,1.0,(.5,.45),(.5,.42)),
      glows=[(.5,.43,430,A,.2,.12,.9,0)],
      em=[dict(r=(.2,.8,.25,.62),rate=6,v=(0,-.01),life=(2,3),size=(2,5),col=G,a=.8)],
      shakes=[(23.9,6),(25.5,6),(27.0,6),(28.2,5)]),
 dict(t0=29.07, f='cena6', cam=(1.2,1.15,(.42,.15),(.5,.4)),
      glows=[(.5,.39,300,A,.2,.15,1.0,0)],
      em=[dict(r=(.42,.50,.19,.22),rate=18,v=(0,.07),life=(2.5,3),size=(3,7),col=G,a=.9),
          dict(r=(.1,.9,.1,.7),rate=4,v=(0,-.01),life=(4,6),size=(1.5,3),col=G,a=.4)],shakes=[]),
 dict(t0=37.99, f='cena7', cam=(1.0,1.25,(.5,.5),(.55,.35)),
      glows=[(.5,.30,330,A,.2,.1,.8,0)],
      em=[dict(r=(.42,.58,.28,.32),rate=6,v=(0,-.06),life=(4,6),size=(40,90),col=(215,215,220),a=.10,soft=True),
          dict(r=(.5,.6,.30,.34),rate=3,v=(0,-.03),life=(2,3),size=(2,4),col=G,a=.8)],shakes=[]),
 dict(t0=45.67, f='cena8', cam=(1.0,1.35,(.5,.5),(.55,.28)),
      glows=[(.57,.27,290,A,.4,.25,.7,0)],
      em=[dict(r=(.3,.9,.1,.5),rate=8,v=(0,-.008),life=(4,7),size=(1.5,3.5),col=G,a=.6)],shakes=[]),
]
for i,s in enumerate(S): s['t1']=S[i+1]['t0'] if i+1<len(S) else DUR+1

# ---------- imagens (normaliza brilho do fundo para um navy escuro parecido)
def load(f):
    im=cv2.imread(f'{ROOT}/cenas/{f}.jpg').astype(np.float32)
    patch=im[int(.55*im.shape[0]):int(.9*im.shape[0]),:int(.9*im.shape[1])]
    lum=patch.mean()
    gain=min(1.0,max(.55,26.0/max(lum,1)))
    return np.clip(im*gain,0,255).astype(np.float32)
for s in S: s['img']=load(s['f'])

sprite=None
def get_sprite():
    global sprite
    n=64; y,x=np.mgrid[-1:1:n*1j,-1:1:n*1j]
    sprite=np.clip(1-np.sqrt(x*x+y*y),0,1)**2
    return sprite
get_sprite()
hard=np.clip(1-np.sqrt(np.add.outer(np.linspace(-1,1,64)**2,np.linspace(-1,1,64)**2)),0,1)**.6

ease=lambda x: x*x*(3-2*x) if 0<=x<=1 else (0 if x<0 else 1)
def camera(s,t):
    z0,z1,c0,c1=s['cam']; d=s['t1']-s['t0']; k=ease((t-s['t0'])/d)
    z=z0+(z1-z0)*k; cx=c0[0]+(c1[0]-c0[0])*k; cy=c0[1]+(c1[1]-c0[1])*k
    cx+=.004*math.sin(.7*t); cy+=.003*math.sin(.5*t+1)
    cx=min(max(cx,.5/z),1-.5/z); cy=min(max(cy,.5/z),1-.5/z)
    sx=0;sy=0
    for t0,a in s['shakes']:
        if t>=t0: dt=t-t0; sx+=a*math.exp(-dt*6)*math.sin(45*dt); sy+=a*.6*math.exp(-dt*6)*math.cos(37*dt)
    return z,cx,cy,sx,sy
def to_screen(z,cx,cy,sx,sy,u,v):
    return (u-cx)*W*z+W/2+sx,(v-cy)*H*z+H/2+sy

class Em:
    def __init__(s,cfg,t0):
        s.c=cfg; s.p=[]; s.acc=0; s.last=None
        # pré-aquece
        life=sum(cfg['life'])/2
        n=int(cfg['rate']*life*.8)
        for _ in range(n): s.spawn(random.uniform(0,life))
    def spawn(s,age=0):
        c=s.c; u0,u1,v0,v1=c['r']
        life=random.uniform(*c['life'])
        v=c['v']; jx=c.get('jx',0)
        s.p.append(dict(u=random.uniform(u0,u1),v=random.uniform(v0,v1),
            vu=v[0]+random.uniform(-.006,.006)+random.uniform(-jx,jx),vv=v[1]*random.uniform(.7,1.3),
            age=age,life=life,size=random.uniform(*c['size']),ph=random.uniform(0,6.28)))
    def step(s,dt):
        c=s.c; s.acc+=c['rate']*dt
        while s.acc>=1: s.acc-=1; s.spawn()
        for p in s.p: p['age']+=dt; p['u']+=p['vu']*dt; p['v']+=p['vv']*dt
        s.p=[p for p in s.p if p['age']<p['life']]

def add_sprite(buf,x,y,diam,col,alpha,spr):
    d=int(max(3,diam)); 
    x0=int(x-d/2); y0=int(y-d/2)
    if x0>=W or y0>=H or x0+d<=0 or y0+d<=0: return
    sp=cv2.resize(spr,(d,d),interpolation=cv2.INTER_LINEAR)
    xa,ya=max(x0,0),max(y0,0); xb,yb=min(x0+d,W),min(y0+d,H)
    sp=sp[ya-y0:yb-y0, xa-x0:xb-x0,None]
    buf[ya:yb,xa:xb]+=sp*np.array(col,np.float32)*alpha

def add_glow(buf,x,y,r,col,k):
    add_sprite(buf,x,y,2*r,col,k*1.0,sprite)

# ---------- legendas
font=ImageFont.truetype(FONT,54)
cap_imgs=[]
for c in caps:
    text=c['text'].upper()
    tmp=Image.new('RGBA',(1,1)); d=ImageDraw.Draw(tmp)
    bb=d.textbbox((0,0),text,font=font,stroke_width=5)
    w,h=bb[2]-bb[0]+24,bb[3]-bb[1]+24
    im=Image.new('RGBA',(w,h),(0,0,0,0)); d=ImageDraw.Draw(im)
    d.text((12-bb[0],12-bb[1]),text,font=font,fill=(255,255,255,255),stroke_width=5,stroke_fill=(10,12,18,255))
    a=np.array(im)
    if w>660: s=660/w; a=cv2.resize(a,(int(w*s),int(h*s)),interpolation=cv2.INTER_AREA)
    cap_imgs.append(a)
def draw_caption(frame,t):
    for c,a in zip(caps,cap_imgs):
        if c['start']<=t<c['end']+0.05:
            k=min(1,(t-c['start'])/.12); sc=.85+.15*(1-(1-k)**3); al=k
            h,w=a.shape[:2]; nw,nh=int(w*sc),int(h*sc)
            im=cv2.resize(a,(nw,nh),interpolation=cv2.INTER_LINEAR)
            x=(W-nw)//2; y=int(.80*H-nh/2)
            rgb=im[:,:,[2,1,0]].astype(np.float32); alpha=im[:,:,3:4].astype(np.float32)/255*al
            roi=frame[y:y+nh,x:x+nw]; roi[:]=roi*(1-alpha)+rgb*alpha
            return

yy,xx=np.mgrid[0:H,0:W]
vign=(1-.38*(((xx-W/2)/(W/2))**2+((yy-H/2)/(H/2))**2)/2)[:,:,None].astype(np.float32)

def render_scene(si,t,ems):
    s=S[si]; z,cx,cy,sx,sy=camera(s,t)
    img=s['img']; ih,iw=img.shape[:2]
    kx=z*W/iw; ky=z*H/ih
    M=np.array([[kx,0,W/2-cx*iw*kx+sx],[0,ky,H/2-cy*ih*ky+sy]],np.float32)
    frame=cv2.warpAffine(img,M,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    add=np.zeros_like(frame)
    # brilhos pulsantes
    for (u,v,r,col,k,amp,f,ramp) in s['glows']:
        x,y=to_screen(z,cx,cy,sx,sy,u,v)
        inten=k*(1+amp*math.sin(2*math.pi*f*t+u*7))
        if ramp: inten*=min(1,(t-s['t0'])/ramp)
        add_glow(add,x,y,r*z,col,inten)
    # partículas
    for e in ems[si]:
        for p in e.p:
            fade=min(1,p['age']/.5,(p['life']-p['age'])/.7)
            x,y=to_screen(z,cx,cy,sx,sy,p['u'],p['v'])
            tw=.75+.25*math.sin(5*t+p['ph'])
            c=e.c
            add_sprite(add,x,y,p['size']*z*(2.6 if not c.get('soft') else 1),c['col'],c['a']*fade*tw,sprite if True else hard)
    frame=frame+add
    return frame

def frame_at(t,ems):
    si=max(i for i,s in enumerate(S) if s['t0']<=t+1e-6)
    f=render_scene(si,t,ems)
    if si>0 and t-S[si]['t0']<.35:
        k=ease((t-S[si]['t0'])/.35)
        prev=render_scene(si-1,t,ems)
        f=prev*(1-k)+f*k
    f=f*vign
    f+=np.random.randn(H,W,1).astype(np.float32)*2.2
    f=np.clip(f,0,255)
    draw_caption(f,t)
    return f.astype(np.uint8)

# ---------- áudio
def mix_audio(out):
    sfx=[(0.4,'rubberduck-general-100-2/sfx100v2_stones_01.ogg',.5),(11.2,'rubberduck-water-40/bubble_02.ogg',.4),
         (16.0,'rubberduck-water-40/bubble_01.ogg',.35),(23.9,'kenney-interface/click_001.ogg',.6),
         (31.3,'rubberduck-water-40/bubble_03.ogg',.4),(43.2,'kenney-interface/drop_002.ogg',.5),(47.6,'kenney-rpg/creak3.ogg',.4)]
    cmd=['ffmpeg','-v','error','-y','-i',f'{ROOT}/_CLAUDE/audio/narration.wav','-stream_loop','-1','-i',f'{LIB}/music/bgm-easy-lemon.mp3',
         '-stream_loop','-1','-i',f'{LIB}/rubberduck-general-100-2/sfx100v2_loop_ambient_01.ogg']
    for _,p,_ in sfx: cmd+=['-i',f'{LIB}/{p}']
    fc=['[0:a]volume=1.0[v]',f'[1:a]atrim=0:{DUR},volume=0.10,afade=t=in:d=1.5,afade=t=out:st={DUR-2.5}:d=2.5[m]',
        f'[2:a]atrim=0:{DUR},volume=0.03[a]']
    names=['v','m','a']
    for i,(t,_,g) in enumerate(sfx):
        fc.append(f'[{3+i}:a]adelay={int(t*1000)}|{int(t*1000)},volume={g}[s{i}]'); names.append(f's{i}')
    fc.append(''.join(f'[{n}]' for n in names)+f'amix=inputs={len(names)}:normalize=0:duration=first,alimiter=limit=0.95[out]')
    cmd+=['-filter_complex',';'.join(fc),'-map','[out]','-t',str(DUR),'-ar','48000',out]
    subprocess.run(cmd,check=True)

def main():
    out=f'{ROOT}/mel-que-nunca-estraga_v02.mp4' if LIMIT>=DUR else f'{ROOT}/_CLAUDE/teste_v02.mp4'
    wav=f'{ROOT}/_CLAUDE/mix_v02.wav'; mix_audio(wav)
    ems=[[Em(c,s['t0']) for c in s['em']] for s in S]
    ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-',
        '-i',wav,'-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-t',str(min(LIMIT,DUR)),
        '-movflags','+faststart',out],stdin=subprocess.PIPE)
    n=int(min(LIMIT,DUR)*FPS); dt=1/FPS
    for i in range(n):
        t=i*dt
        for el in ems:
            for e in el: e.step(dt)
        ff.stdin.write(frame_at(t,ems).tobytes())
    ff.stdin.close(); ff.wait(); print('ok',out)
main()
