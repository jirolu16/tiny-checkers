import json,os
from urllib.request import*
E=os.getenv("MAKEFUN_ENV_URL")
M=10**5
ND=16e3
B=int.bit_count
L=lambda x:x.bit_length()-1
def post(p,b):
 with urlopen(Request(E+p,data=json.dumps(b).encode())) as s:return json.load(s)
ST=[-1]*128;JU=[-1]*128;PM=[0]*32;PK=PM[:]
AD=(0,0,2,4,7,11,16,0)
for q in range(32):
 r=q>>2;f=(q&3)*2+(r&1)
 for d in range(4):
  dr=1 if d<2 else -1;df=-1 if d%2==0 else 1
  a=r+dr;c=f+df
  if 0<=a<8 and 0<=c<8:ST[q*4+d]=a*4+c//2
  a+=dr;c+=df
  if 0<=a<8 and 0<=c<8:JU[q*4+d]=a*4+c//2
 v=AD[r]
 if 1<r<6 and 1<f<6:v+=3
 if f in(0,7):v-=1
 if r==0:v+=8 if f%4==2 else 4*(f==4)
 PM[q]=v;PK[q]=3*(min(f,7-f)+min(r,7-r))-6
def gn(b,w,k,s):
 us,th=(b,w)if s==0 else(w,b);oc=b|w;cr=15<<28*s
 mv=[]
 def jp(st,q,kg,fi,la,occ,tm,tk):
  an=0
  for d in range(fi,la):
   l=JU[q*4+d]
   if l<0 or occ>>l&1:continue
   m=ST[q*4+d]
   if tm>>m&1==0:continue
   an=1;t=tk|1<<m
   if not kg and cr>>l&1:mv.append(st|l<<5|1024|t<<11)
   else:jp(st,l,kg,fi,la,occ&~(1<<m),tm&~(1<<m),t)
  if not an and tk:mv.append(st|q<<5|tk<<11)
 x=us
 while x:
  l=x&-x;q=L(l);x^=l;kg=k>>q&1
  fi,la=(0,4)if kg else((0,2)if s==0 else(2,4))
  jp(q,q,kg,fi,la,oc&~(1<<q),th,0)
 if mv:return mv
 x=us
 while x:
  l=x&-x;q=L(l);x^=l;kg=k>>q&1
  fi,la=(0,4)if kg else((0,2)if s==0 else(2,4))
  for d in range(fi,la):
   t=ST[q*4+d]
   if t>=0 and not oc>>t&1:mv.append(q|t<<5|(1024 if not kg and cr>>t&1 else 0))
 return mv
def ev(b,w,k,s):
 mt=0;ps=0
 x=b
 while x:
  l=x&-x;q=L(l);x^=l
  if k>>q&1:mt+=135;ps+=PK[q]
  else:mt+=100;ps+=PM[q]
 x=w
 while x:
  l=x&-x;q=L(l);x^=l
  if k>>q&1:mt-=135;ps-=PK[31-q]
  else:mt-=100;ps-=PM[31-q]
 v=mt+ps+mt*(24-B(b|w))//96
 return v if s==0 else -v
def ap(b,w,k,s,m,c):
 f=m&31;t=m>>5&31;wk=k>>f&1
 nk=k&~c
 if wk:nk^=(1<<f)|(1<<t)
 elif m&1024:nk|=1<<t
 if s==0:return b^(1<<f)|(1<<t),w&~c,nk,1
 return b&~c,w^(1<<f)|(1<<t),nk,0
TT={};NN=0;AB=0;K=[0]*128;KC=K[:];H=[0]*2048
def sr(b,w,k,s,d,a,be,pl,q):
 global NN,AB
 NN+=1
 if NN>ND:AB=1;return 0
 if q>=40:return 0
 key=b|w<<32|k<<64|s<<96|q<<97
 e=TT.get(key)
 tm=-1;tc=0
 if e and e[0]>=d:
  sc=e[1]
  if sc>M-200:sc-=pl
  elif sc<-M+200:sc+=pl
  if e[2]==1:return sc
  if e[2]==2 and sc>=be:return sc
  if e[2]==3 and sc<=a:return sc
  tm=e[3];tc=e[4]
 mv=gn(b,w,k,s)
 n=len(mv)
 if n==0:return -M+pl
 if d<=0 and not mv[0]>>11:return ev(b,w,k,s)
 od=sorted(((1<<30 if m==tm and c==tc else(1<<29)+B(c)*8+B(c&k)*4+(m>>10&1)if c else(1<<28)if m&1024 else(1<<27)+1 if m==K[pl] and c==KC[pl] else H[s<<10|m&1023],m,c)for m,c in((m,m>>11)for m in mv)),reverse=True)
 a0=a;bs=-M-1;bm=mv[0];bc=bm>>11
 for v,m,c in od:
  nb,nw,nk,ns=ap(b,w,k,s,m,c)
  sc=-sr(nb,nw,nk,ns,d-1,-be,-a,pl+1,0 if c else q+1)
  if AB:return 0
  if sc>bs:bs=sc;bm=m;bc=c
  if sc>a:a=sc
  if a>=be:
   if c==0 and m<1024:
    K[pl]=m;KC[pl]=c;H[s<<10|m&1023]+=d*d+1
   break
 fl=3 if bs<=a0 else 2 if bs>=be else 1
 ss=bs+pl if bs>M-200 else bs-pl if bs<-M+200 else bs
 TT[key]=(d,ss,fl,bm,bc)
 return bs
def rt(b,w,k,s,q,lg):
 if len(lg)==1:return lg[0][1]
 global NN,AB
 od=[[0,m,m>>11,t] for m,t in lg]
 NN=0
 for d in range(1,17):
  AB=0;al=-M-1
  for r in od:
   nb,nw,nk,ns=ap(b,w,k,s,r[1],r[2])
   r[0]=-sr(nb,nw,nk,ns,d-1,-M-1,-al,1,0 if r[2] else q+1)
   if AB:break
   if r[0]>al:al=r[0]
  if AB:break
  od.sort(key=lambda r:-r[0])
  if od[0][0]>=M-128:break
 return od[0][3]
def pv(s,b,w,k,sd):
 q=[(int(s[i+1])-1)*4+(ord(s[i])-97)//2 for i in range(0,len(s),2)]
 f=q[0];t=q[-1];c=0
 for a,bb in zip(q,q[1:]):
  ra=a>>2;rb=bb>>2
  if abs(rb-ra)==2:
   fa=(a&3)*2+(ra&1);fb=(bb&3)*2+(rb&1)
   c|=1<<((ra+rb)//2*4+(fa+fb)//4)
 cr=1024*(k>>f&1==0 and(t>=28 if not sd else t<4))
 return f|t<<5|cr|c<<11,s
def ch(pos,lg):
 s,sd,q=pos.split();sd=sd=='w';q=int(q)
 b=w=k=0
 for i,pc in enumerate(s):
  if pc in 'bB':b|=1<<i
  elif pc in 'wW':w|=1<<i
  if pc.isupper():k|=1<<i
 return rt(b,w,k,sd,q,[pv(x,b,w,k,sd) for x in lg])
while 1:
 g=post("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":g=post("/move",{"game":g["game"],"move":ch(g["position"],g["legal_moves"])})
