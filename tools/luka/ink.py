import cv2,numpy as np
from scipy.ndimage import gaussian_filter as G
S=1.6; N=int(900*S); c=cv2.resize(cv2.imread('/home/claude/lk2/crop.png'),(N,N),interpolation=cv2.INTER_CUBIC)
P=lambda a:(np.array(a)*S).astype(np.int32)
hair=P([(300,410),(275,340),(265,260),(285,170),(340,95),(420,58),(510,55),(590,90),(640,150),(672,220),(680,310),(655,385),(632,400),(600,380),(560,345),(530,405),(495,392),(450,380),(410,402),(350,440),(320,430)])
face=P([(300,405),(350,300),(640,300),(638,410),(632,500),(600,565),(545,612),(500,622),(440,600),(385,550),(357,492),(320,480),(300,440)])
body=P([(60,900),(100,790),(180,650),(190,600),(222,518),(290,515),(345,500),(365,530),(420,590),(500,622),(560,600),(620,518),(662,560),(676,640),(650,720),(640,820),(596,900)])
sil=np.zeros((N,N),np.uint8); [cv2.fillPoly(sil,[p],1) for p in (hair,face,body)]
k=lambda r:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r+1,2*r+1))
m=np.full((N,N),cv2.GC_BGD,np.uint8); m[cv2.dilate(sil,k(20))>0]=cv2.GC_PR_BGD; m[sil>0]=cv2.GC_PR_FGD; m[cv2.erode(sil,k(24))>0]=cv2.GC_FGD
cv2.grabCut(c,m,None,np.zeros((1,65)),np.zeros((1,65)),6,cv2.GC_INIT_WITH_MASK)
a=((m==1)|(m==3)).astype(np.uint8); a=cv2.morphologyEx(cv2.morphologyEx(a,cv2.MORPH_OPEN,k(7)),cv2.MORPH_CLOSE,k(9))
n,l,st,_=cv2.connectedComponentsWithStats(a); a=(l==1+np.argmax(st[1:,4])).astype(np.uint8)
a=(G(a.astype(float),4)>.5).astype(np.uint8)
# cartoon it a little: bigger eyes
yy,xx=np.mgrid[0:N,0:N].astype(np.float32); mx,my=xx.copy(),yy.copy()
for ex,ey,r,s in ((451,427,62,.30),(588,416,56,.30)):
    ex,ey,r=ex*S,ey*S,r*S; d=np.hypot(xx-ex,yy-ey)/r; w=np.where(d<1,(1-d*d)**2,0)*s; mx-=(xx-ex)*w; my-=(yy-ey)*w
c=cv2.remap(c,mx,my,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
s=c.copy()
for _ in range(5): s=cv2.bilateralFilter(s,9,28,7)
g=cv2.cvtColor(s,cv2.COLOR_BGR2GRAY).astype(float)/255; lab=cv2.cvtColor(s,cv2.COLOR_BGR2LAB).astype(float)
# regions
hm=np.zeros((N,N),np.uint8);cv2.fillPoly(hm,[cv2.convexHull(hair)],1)
bm=np.zeros((N,N),np.uint8);cv2.fillPoly(bm,[body],1)
bm=cv2.dilate(bm,k(18)); 
fm=np.zeros((N,N),np.uint8);cv2.fillPoly(fm,[face],1)
skin=((g>.42)&(lab[...,1]>131)).astype(np.uint8)
up=yy<450*S
sp=np.zeros((N,N),np.uint8)
cv2.fillPoly(sp,[P([(300,408),(322,418),(345,436),(352,392),(400,384),(428,345),(470,306),(520,296),(556,276),(596,284),(622,340),(630,398),(644,402),(638,430),(632,500),(600,565),(545,612),(500,622),(440,600),(385,550),(360,494),(335,488),(312,455)])],1)
sp=(G(sp.astype(float),3)>.5)
isskin=(sp&~((g<.36)&(yy<398*S))).astype(np.uint8)
isskin=cv2.morphologyEx(cv2.morphologyEx(isskin,cv2.MORPH_OPEN,k(3)),cv2.MORPH_CLOSE,k(2))
isbody=((bm>0)&(fm==0)&(yy>495*S)).astype(np.uint8)
ishair=((isskin==0)&(isbody==0)).astype(np.uint8)
eye=np.zeros((N,N),np.uint8)
for ex,ey,rx,ry in ((451,427,40,24),(588,416,37,23)): cv2.ellipse(eye,(int(ex*S),int(ey*S)),(int(rx*S),int(ry*S)),0,0,360,1,-1)
mouth=np.zeros((N,N),np.uint8);cv2.ellipse(mouth,(int(518*S),int(576*S)),(int(45*S),int(20*S)),-3,0,360,1,-1)
B=lambda h:np.array([int(h[i:i+2],16) for i in (5,3,1)],float)
out=np.zeros((N,N,3)); 
def tones(mask,lv,cols):
    q=G(g,2.2); t=np.digitize(q,lv)
    for i,h in enumerate(cols): out[(mask>0)&(t==i)]=B(h)
tones(ishair,(.17,.30,.44),('#4a2f20','#6d4830','#8f633f','#b88a58'))
gs=g.copy(); low=G(np.where(sp,g,0),70)/np.maximum(G(sp.astype(float),70),.05); g=np.where(sp,g/np.maximum(low,.2)*.66,g)
tones(isskin,(.46,.57,.70),('#d99a7c','#edbd9f','#f8d9c3','#fce9da'))
g=gs; g=G(gs,3); tones(isbody,(.17,.24,.33),('#33404f','#435263','#526276','#5f7085')); g=gs
e=eye>0; q=np.clip((G(g,1)-.12)/.62,0,1)[...,None]; ec=(1-q)*B('#2a1c14')+q*B('#fffdf8'); iris=(g>.18)&(g<.42); ec[iris]=B('#6b5a48'); out[e&(g<.42)]=ec[e&(g<.42)]
red=(mouth>0)&(lab[...,1]>146); out[red]=B('#e08d82')
for bx,by,rx,ry,o1 in ((420,520,34,24,.42),(603,498,24,24,.34)):   # rosy cheeks
    w=(np.exp(-(((xx/S-bx)/rx)**2+((yy/S-by)/ry)**2))*o1*(isskin>0))[...,None]; out=out*(1-w)+B('#ee8a72')*w
# ink
g0=cv2.cvtColor(cv2.bilateralFilter(c,9,22,5),cv2.COLOR_BGR2GRAY).astype(float)/255
def xdog(sg,p,ep,ph):
    d=(1+p)*G(g0,sg)-p*G(g0,sg*1.6); return np.where(d>=ep,1,1+np.tanh(ph*(d-ep)))
def lines(sg,t,gain): d=G(g0,sg)-G(g0,sg*1.7); return np.clip(1+(d+t)*gain,0,1)
ln=np.where(ishair>0,lines(1.7,.0035,190),np.where(isbody>0,lines(2.6,.0045,170),lines(2.2,.0065,150)))
ln=np.where(eye>0,np.minimum(lines(1.8,.008,110),1),ln)
# engraver's hatching in the shade of the face and hoodie
def hat(ang,gap,th): u=(xx*np.cos(ang)+yy*np.sin(ang)); return np.abs(((u/gap)%1)-.5)*2>th
sq=G(g,5); hf=(isskin>0)&(eye==0)&(yy>470*S)&(xx+yy*.55<(395+520*.55)*S+0*yy)&(xx>330*S); hb=(isbody>0)&(sq<.18)
dark=np.ones((N,N)); dark[hf&hat(.9,9,.80)]=.5; dark[hb&hat(2.2,10,.80)]=.35
ln=np.minimum(ln,G(dark,.7))
inkb=(ln<.6).astype(np.uint8); n,l,st,_=cv2.connectedComponentsWithStats(inkb,connectivity=8); ar=st[:,4]; mn=np.where(isbody>0,260,np.where(ishair>0,70,60)); small=(l>0)&(ar[l]<mn)&(eye==0)
ln=np.where(cv2.dilate(small.astype(np.uint8),k(3))>0,1,ln)
# outline
al=a.astype(np.uint8); edge=al-cv2.erode(al,k(4)); ln=np.where(edge>0,0,ln)
# region seams (jaw on hoodie)
sm=cv2.morphologyEx(((isskin>0)&(al>0)).astype(np.uint8),cv2.MORPH_GRADIENT,k(1)); jaw=(sm>0)&(yy>495*S); ln=np.where(cv2.dilate(jaw.astype(np.uint8),k(1))>0,0.0,ln)
L=G(ln,.8)[...,None]; o=out*L+B('#241811')*(1-L)
A=G(al.astype(float),1.1)
fade=np.ones_like(A)
def comp(o,A):
    # big head, small body
    head=((ishair>0)|(isskin>0))&(al>0)&((yy<500*S)|(isskin>0)); hd=cv2.dilate(head.astype(np.uint8),k(3)); h=G(hd.astype(float),1.1)*A
    f=.74; M=np.float32([[f,0,(1-f)*490*S],[0,f,(1-f)*575*S]])
    bo=cv2.warpAffine(o,M,(N,N),flags=cv2.INTER_AREA); bA=cv2.warpAffine(A*(isbody>0),M,(N,N),flags=cv2.INTER_AREA)
    u=h[...,None]; oo=o*u+bo*(1-u); return oo,h+bA*(1-h)
o,A=comp(o,A)
rgba=np.dstack([o,A*255]).clip(0,255).astype(np.uint8)
y0,y1,x0,x1=[int(v*S) for v in (30,765,150,705)]
r=cv2.resize(rgba[y0:y1,x0:x1],None,fx=.75,fy=.75,interpolation=cv2.INTER_AREA); cv2.imwrite('/home/claude/lk2/luka.png',r)
f=r[...,3:]/255.; cv2.imwrite('/home/claude/lk2/a.png',(r[...,:3]*f+np.array([236,242,244])*(1-f)).astype(np.uint8)); print(r.shape)
