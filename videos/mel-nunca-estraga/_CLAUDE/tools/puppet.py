#!/usr/bin/env python3
"""Animação tipo 'fantoche': recorta peças das imagens e anima cada uma por código.
Uso: python3 puppet.py <saida.mp4> [segundos]"""
import sys, math, subprocess
import numpy as np, cv2
ROOT='/home/user/Aura2Brasil/videos/mel-nunca-estraga/cenas'
OW,OH,FPS=720,1280,30

def bgmask(im, box, thr=22, extra=None):
    x0,y0,x1,y1=box
    bg=np.median(im,axis=1,keepdims=True)           # fundo ~ gradiente vertical
    d=np.abs(im-bg).max(axis=2)
    m=np.zeros(im.shape[:2],np.uint8); m[y0:y1,x0:x1]=(d[y0:y1,x0:x1]>thr)
    if extra is not None: m&=extra
    m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((9,9),np.uint8))
    m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((3,3),np.uint8))
    # preenche buracos
    cs,_=cv2.findContours(m,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE)
    f=np.zeros_like(m); cv2.drawContours(f,cs,-1,1,-1)
    return f

class Layer:
    def __init__(s,im,mask,pivot,fn):
        ys,xs=np.where(mask>0); s.b=(xs.min()-6,ys.min()-6,xs.max()+7,ys.max()+7)
        x0,y0,x1,y1=s.b; x0=max(x0,0);y0=max(y0,0); s.b=(x0,y0,x1,y1)
        a=cv2.GaussianBlur(cv2.dilate(mask,np.ones((3,3),np.uint8)).astype(np.float32),(0,0),1.1)
        s.rgba=np.dstack([im*a[:,:,None],a*255])[y0:y1,x0:x1].astype(np.float32)
        s.pivot=pivot; s.fn=fn
    def draw(s,canvas,t):
        dx,dy,rot,sx,sy,al=s.fn(t)
        x0,y0,x1,y1=s.b; px,py=s.pivot
        # patch coords -> canvas: translate pivot to origin, scale, rotate, translate back + (dx,dy)
        c,sn=math.cos(math.radians(rot)),math.sin(math.radians(rot))
        A=np.array([[c*sx,-sn*sy],[sn*sx,c*sy]])
        # ponto p (canvas) = pivot + A*(q-pivot) + d, com q = p_patch + (x0,y0)
        off=np.array([px,py])+np.array([dx,dy])-A@np.array([px,py])+A@np.array([x0,y0])
        M=np.hstack([A,off[:,None]]).astype(np.float32)
        H,W=canvas.shape[:2]
        w=cv2.warpAffine(s.rgba,M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT)
        a=(w[:,:,3:4]/255.0)*al
        canvas[:]=canvas*(1-a)+w[:,:,:3]*al

def sprite(n=64):
    y,x=np.mgrid[-1:1:n*1j,-1:1:n*1j]; return np.clip(1-np.sqrt(x*x+y*y),0,1)**2
SP=sprite()
def glow(canvas,x,y,r,col,k):
    d=int(2*r); x0=int(x-r); y0=int(y-r); H,W=canvas.shape[:2]
    sp=cv2.resize(SP,(d,d))
    xa,ya=max(x0,0),max(y0,0); xb,yb=min(x0+d,W),min(y0+d,H)
    if xb<=xa or yb<=ya: return
    canvas[ya:yb,xa:xb]+=sp[ya-y0:yb-y0,xa-x0:xb-x0,None]*np.array(col,np.float32)*k

def inpaint_bg(im,masks):
    m=np.zeros(im.shape[:2],np.uint8)
    for k in masks: m|=cv2.dilate(k,np.ones((9,9),np.uint8))
    return cv2.inpaint(im.astype(np.uint8),m,6,cv2.INPAINT_TELEA).astype(np.float32)

# -------------------------------------------------- CENA 6: abelha
def scene6():
    im=cv2.imread(f'{ROOT}/cena6.jpg').astype(np.float32)
    bee_m=bgmask(im,(300,175,640,485),thr=20)
    H,W=bee_m.shape; yy,xx=np.mgrid[0:H,0:W]
    wing_m=bee_m&((xx<462)&(yy<338)).astype(np.uint8)
    body_m=bee_m&(1-wing_m)
    bg=inpaint_bg(im,[bee_m])
    P=(450,335)  # articulação das asas
    flap=lambda t: .35+.65*abs(math.cos(t*2*math.pi*5.5))
    bob=lambda t:(14*math.sin(t*2.2)+ (t*0), 22*math.sin(t*3.1))
    def body(t): dx,dy=bob(t); return (dx,dy,6*math.sin(t*2.2),1,1,1)
    def wing(t): dx,dy=bob(t); return (dx,dy,-10+10*math.cos(t*2*math.pi*5.5),1,flap(t),1)
    layers=[Layer(im,body_m,P,body),Layer(im,wing_m,P,wing)]
    sparks=[(np.random.uniform(480,600),np.random.uniform(400,520),np.random.uniform(0,1)) for _ in range(40)]
    def frame(t):
        c=bg.copy()
        # brilho do mel pulsando
        glow(c,565,930,330,(60,150,230),.16+.07*math.sin(t*3))
        # faíscas caindo da abelha para o pote
        dx,dy=bob(t); bx,by=480+dx,440+dy
        for i,(sx,sy,ph) in enumerate(sparks):
            k=((t*.55+ph)%1)
            x=bx+(sx-540)*.5+math.sin(k*9+i)*22; y=by+k*(780-by+40)
            a=min(1,k*6)*min(1,(1-k)*5)
            glow(c,x,y,10+6*(i%3),(90,215,255),.9*a)
        for L in layers: L.draw(c,t)
        return c
    return frame
# -------------------------------------------------- CENA 5: bonecos empurrando + germes
def scene5():
    im=cv2.imread(f'{ROOT}/cena5.jpg').astype(np.float32)
    H,W=im.shape[:2]
    gray=im.mean(axis=2); sat=im.max(axis=2)-im.min(axis=2)
    light=((gray>150)&(sat<45)).astype(np.uint8)
    def fig(box):
        m=np.zeros((H,W),np.uint8); x0,y0,x1,y1=box; m[y0:y1,x0:x1]=light[y0:y1,x0:x1]
        m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((7,7),np.uint8))
        n,lab,st,_=cv2.connectedComponentsWithStats(m); k=1+np.argmax(st[1:,4]); 
        mm=(lab==k).astype(np.uint8)
        cs,_=cv2.findContours(mm,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE); f=np.zeros_like(mm); cv2.drawContours(f,cs,-1,1,-1); return f
    fl=fig((110,800,300,1085)); fr=fig((825,800,1015,1085))
    germ_boxes=[(215,282,372,442),(775,285,926,442),(918,488,1068,634),(55,665,172,785),(104,492,212,596),(556,312,660,382)]
    gms=[bgmask(im,b,thr=34) for b in germ_boxes]
    bg=inpaint_bg(im,[fl,fr]+gms)
    cx,cy=565,790
    lf=lambda t:(8*(1+math.sin(t*5))/2+2,0,3*math.sin(t*5),1,1,1)
    rf=lambda t:(-(8*(1+math.sin(t*5+.6))/2+2),0,-3*math.sin(t*5+.6),1,1,1)
    layers=[Layer(im,fl,(210,1060),lf),Layer(im,fr,(920,1060),rf)]
    for i,m in enumerate(gms):
        ys,xs=np.where(m>0); gx,gy=xs.mean(),ys.mean()
        ang=math.atan2(gy-cy,gx-cx); ph=i*1.1
        def fn(t,ang=ang,ph=ph,gx=gx,gy=gy):
            k=((t*.55+ph)%1)        # 0..1: aproxima, bate, repelido
            r=60*(1-abs(2*k-1))**.5*(1 if k<.55 else 0)+ (k>=.55)*0
            hit=max(0,1-abs(k-.5)*8)
            push=-70*hit*0+ (40*math.sin(min(k,.5)*math.pi) if k<.5 else 40*math.exp(-(k-.5)*7)*(-1)+0)
            d=push
            return (math.cos(ang)*(-d)*-1+math.sin(t*6+ph)*3, math.sin(ang)*(-d)*-1+math.cos(t*5+ph)*3, 25*t+ph*40, 1+.12*hit,1+.12*hit,1)
        layers.append(Layer(im,m,(gx,gy),fn))
    def frame(t):
        c=bg.copy()
        glow(c,565,790,430,(60,150,230),.13+.06*math.sin(t*4))
        for L in layers: L.draw(c,t)
        # faísca de impacto
        for i in range(6):
            k=((t*.55+i*1.1)%1)
            if .47<k<.62:
                x=565+math.cos(math.atan2(0,1)+i)*0
        return c
    return frame

def run(out,secs):
    frames=[scene6(),scene5()]
    each=secs/2
    ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{OW}x{OH}','-r',str(FPS),'-i','-',
        '-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p',out],stdin=subprocess.PIPE)
    for si,fr in enumerate(frames):
        for i in range(int(each*FPS)):
            t=i/FPS
            img=np.clip(fr(t),0,255).astype(np.uint8)
            ff.stdin.write(cv2.resize(img,(OW,OH),interpolation=cv2.INTER_AREA).tobytes())
    ff.stdin.close(); ff.wait()
if __name__=='__main__': run(sys.argv[1], float(sys.argv[2]) if len(sys.argv)>2 else 8)
