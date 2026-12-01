import json,os,urllib.request as U
E=os.environ["MAKEFUN_ENV_URL"]
N=["abcdefgh"[s%4*2+(s//4&1)]+str(s//4+1) for s in range(32)]
S=[[-1]*4 for _ in range(32)];J=[[-1]*4 for _ in range(32)]
A=[0,0,2,4,7,11,16,0];PM=[0]*32;PK=[0]*32;DG=[(0,2),(2,4),(0,4)]
for q in range(32):
 r=q>>2;f=(q&3)*2+(r&1);m=A[r]+(3 if 2<=r<=5 and 2<=f<=5 else 0)-(f in(0,7))
 if r==0:m+=8 if f in(2,6) else 4 if f==4 else 0
 PM[q]=m;PK[q]=3*(min(f,7-f)+min(r,7-r))-6
 for d in range(4):
  a,b=((1,-1),(1,1),(-1,-1),(-1,1))[d];x=r+a;y=f+b
  if 0<=x<8 and 0<=y<8:S[q][d]=x*4+(y>>1)
  x+=a;y+=b
  if 0<=x<8 and 0<=y<8:J[q][d]=x*4+(y>>1)
MATE=100000;KING=150;BUD=15e3
ND=[0];TT={};KL=[0]*256;HI=[0]*2048
def ev(B,sd):
 a=b=0
 for i in range(4):
  m=B[i];t=[PM,PK][i&1];v=[100,KING][i&1];g=1-(i>1)*2
  while m:
   x=m&-m;q=x.bit_length()-1;m^=x;a+=g*v;b+=g*t[q if i<2 else 31-q]
 p=(B[0]|B[1]|B[2]|B[3]).bit_count();s=a+b+a*(24-p)//96
 return s*(1-2*sd)
def hv(B,sd,cp):
 o=sd*2;us=B[o]|B[o+1];th=B[2-o]|B[3-o];ki=B[o+1];oc=us|th;m=us
 while m:
  x=m&-m;q=x.bit_length()-1;m^=x;k=ki>>q&1;f,l=DG[2 if k else sd]
  for d in range(f,l):
   t=J[q][d] if cp else S[q][d]
   if t>=0 and not oc>>t&1 and (not cp or th>>S[q][d]&1):return 1
 return 0
def jp(st,q,k,f,l,oc,th,tk,cr,pa,out):
 a=0
 for d in range(f,l):
  n=J[q][d]
  if n<0 or oc>>n&1:continue
  m=S[q][d]
  if not th>>m&1:continue
  a=1;t=tk|(1<<m)
  if not k and cr>>n&1:out.append((st,n,t,1,pa+[n]))
  else:jp(st,n,k,f,l,oc&~(1<<m),th&~(1<<m),t,cr,pa+[n],out)
 if not a and tk:out.append((st,q,tk,0,pa))
def gm(B,sd):
 o=sd*2;us=B[o]|B[o+1];th=B[2-o]|B[3-o];ki=B[o+1];oc=us|th;out=[];cr=0xF0000000 if sd==0 else 15;m=us
 while m:
  x=m&-m;q=x.bit_length()-1;m^=x;k=ki>>q&1;f,l=DG[2 if k else sd]
  jp(q,q,k,f,l,oc^x,th,0,cr,[],out)
 if out:return out,1
 m=us
 while m:
  x=m&-m;q=x.bit_length()-1;m^=x;k=ki>>q&1;f,l=DG[2 if k else sd]
  for d in range(f,l):
   t=S[q][d]
   if t>=0 and not oc>>t&1:out.append((q,t,0,1 if not k and cr>>t&1 else 0,[t]))
 return out,0
def mk(B,sd,fr,to,cp,cr):
 o=sd*2;e=2-o;C=B[:];wk=bool(B[o+1]>>fr&1)
 C[e]&=~cp;C[e+1]&=~cp;C[o]&=~(1<<fr)
 if cr or wk:C[o+1]=C[o+1]&~(1<<fr)|(1<<to)
 else:C[o]|=1<<to
 return C
def sr(B,sd,q,d,a,b,p):
 ND[0]+=1
 if ND[0]>BUD:raise ValueError
 if q>=40:return 0
 if d<=0 and not hv(B,sd,1):
  if hv(B,sd,0):return ev(B,sd)
  return -MATE+p
 mv,cp=gm(B,sd)
 if not mv:return -MATE+p
 if d<=0 and not cp:return ev(B,sd)
 k=(*B,sd,q);e=TT.get(k);tm=None
 if e and e[0]>=d:
  s=e[1]
  if e[2]==1 or e[2]==2 and s>=b or e[2]==3 and s<=a:return s
  tm=e[3]
 mv.sort(key=lambda v:1<<30 if tm is not None and v==tm else (1<<29)+v[2].bit_count()*8+v[3] if v[2] else 1<<28 if v[3] else 1<<27 if v==KL[p*2] or v==KL[p*2+1] else HI[sd*1024+v[0]*32+v[1]],reverse=True)
 be=-MATE-1;bmv=mv[0];a0=a
 for v in mv:
  fr,to,cp2,cr,pa=v
  s=-sr(mk(B,sd,fr,to,cp2,cr),sd^1,0 if cp2 else q+1,d-1,-b,-a,p+1)
  if s>be:be=s;bmv=v
  if s>a:a=s
  if a>=b:
   if not cp2 and not cr:
    KL[p*2+1]=KL[p*2];KL[p*2]=v;HI[sd*1024+fr*32+to]+=d*d+1
   break
 TT[k]=(d,be,3 if be<=a0 else 2 if be>=b else 1,bmv)
 return be
def rt(B,sd,q):
 mv,cp=gm(B,sd)
 if len(mv)==1:return mv[0]
 ND[0]=0;KL[:]=[0]*256;HI[:]=[0]*2048;be=mv[0];odr=list(mv)
 for d in range(1,64):
  try:
   sc=[];al=-MATE-1
   for v in odr:
    fr,to,cp2,cr,pa=v
    s=-sr(mk(B,sd,fr,to,cp2,cr),sd^1,0 if cp2 else q+1,d-1,-MATE-1,-al,1)
    sc.append((s,v))
    if s>al:al=s
   sc.sort(key=lambda x:-x[0]);be=sc[0][1];odr=[v for _,v in sc]
   if sc[0][0]>=MATE-200:break
  except ValueError:break
 return be
def post(p,b):
 with U.urlopen(E+p,json.dumps(b).encode()) as x:return json.load(x)
def ch(g):
 s,w,q=g["position"].split();sd=w!="b";q=int(q);B=[0]*4
 for i,c in enumerate(s):
  if c!=".":B["bBwW".index(c)]|=1<<i
 lg=g["legal_moves"]
 if len(lg)==1:return lg[0]
 try:
  v=rt(B,sd,q);t=N[v[0]]+"".join(N[x] for x in v[4])
  if t in lg:return t
 except Exception:pass
 return lg[0]
if __name__=="__main__":
 while 1:
  g=post("/game",{})
  if g["status"]=="done":break
  while g["status"]=="your_move":g=post("/move",{"game":g["game"],"move":ch(g)})
