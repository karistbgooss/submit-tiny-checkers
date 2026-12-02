import json,os
from urllib.request import Request,urlopen
U=os.environ["MAKEFUN_ENV_URL"]
NB=10000
MT=100000
S=[ord(c)-49 for c in '05005600670078009:12:;23;<34<0400=05=>56>?67?@78AB9:BC:;CD;<D0<00E0=EF=>FG>?GH?@IJABJKBCKLCDL0D00M0EMNEFNOFGOPGH00IJ00JK00KL00L0']
M=[ord(c)-49 for c in '09591110266358847;;8<??;@AAA1110']
TT={};KL=[0]*256;HI=[0]*2048
NI=0;LM=0;AB=False
def Jm(c,s,o,t,p,k,d0,d1,v,sd):
 a=False
 for d in range(d0,d1+1):
  m=S[c*4+d]
  if m<0 or not(t>>m)&1:continue
  l=S[m*4+d]
  if l<0 or(o>>l)&1:continue
  a=True;n=p|(1<<m)
  if(not k)and(l>=28 if sd==0 else l<4):v.append(s|(l<<5)|(n<<10)|(1<<42))
  else:Jm(l,s,o&~(1<<m),t&~(1<<m),n,k,d0,d1,v,sd)
 if not a and p:v.append(s|(c<<5)|(p<<10))
 return a
def G(B,W,K,sd):
 u=B if sd==0 else W;o=B|W;t=o^u;v=[];z=[]
 x=u
 while x:
  l=x&-x;q=l.bit_length()-1;x^=l;k=(K>>q)&1;d0,d1=(0,3) if k else(sd*2,sd*2+1)
  if not Jm(q,q,o&~(1<<q),t,0,k,d0,d1,v,sd):
   for d in range(d0,d1+1):
    y=S[q*4+d]
    if y>=0 and not(o>>y)&1:
     cr=(not k)and(y>=28 if sd==0 else y<4)
     z.append(q|(y<<5)|(1<<42 if cr else 0))
 return v if v else z
def Mk(B,W,K,sd,q,m):
 f=m&31;t=(m>>5)&31;c=(m>>10)&0xFFFFFFFF;w=(m>>42)&1;k=(K>>f)&1
 X,Y=((B&~(1<<f))|(1<<t),W&~c) if sd==0 else(B&~c,(W&~(1<<f))|(1<<t))
 Z=(K&~c)&~(1<<f)
 if k or w:Z|=1<<t
 return X,Y,Z,0 if c else q+1
def E(B,W,K,sd):
 a=p=0
 for X,Y in((B,1),(W,-1)):
  x=X
  while x:
   l=x&-x;o=l.bit_length()-1;x^=l;k=(K>>o)&1;s=31-o if Y<0 else o
   a+=Y*(300 if k else 100)
   if k:f=(s&3)*2+((s>>2)&1);r=s>>2;p+=Y*(3*(min(f,7-f)+min(r,7-r))-6)
   else:p+=Y*M[s]
 n=(B|W).bit_count();s=a+p+a*(24-n)//96
 return s if sd==0 else -s
def O(mv,K,sd,pl,tm):
 def ky(m):
  if m==tm:return 1<<60
  c=(m>>10)&0xFFFFFFFF
  if c:return(1<<50)+c.bit_count()*100+((c&K).bit_count())*200+((m>>42)&1)
  if(m>>42)&1:return 1<<40
  if m==KL[pl*2] or m==KL[pl*2+1]:return 1<<30
  return HI[sd*1024+(m&1023)]
 mv.sort(key=ky,reverse=True)
def S_(B,W,K,sd,q,pl,dp,al,be,cl):
 global NI,AB
 NI+=1
 if LM and NI>=LM:AB=True;return 0
 if q>=40:return 0
 mv=G(B,W,K,sd)
 if not mv:return -MT+pl
 if pl>=cl:return 0
 if dp<=0 and not(mv[0]>>10):return E(B,W,K,sd)
 ky=B|(W<<32)|(K<<64)|(sd<<96)|(q<<97)
 e=TT.get(ky);tm=e[3] if e else -1
 if e and e[0]>=dp:
  s=e[1]
  if e[2]==1 or(e[2]==2 and s>=be)or(e[2]==3 and s<=al):return s
 O(mv,K,sd,pl,tm)
 a0=al;bs=-MT-1;bm=mv[0]
 for m in mv:
  B2,W2,K2,q2=Mk(B,W,K,sd,q,m)
  s=-S_(B2,W2,K2,sd^1,q2,pl+1,dp-1,-be,-al,cl)
  if AB:return 0
  if s>bs:bs=s;bm=m
  if s>al:al=s
  if al>=be:
   KL[pl*2+1]=KL[pl*2];KL[pl*2]=m
   h=sd*1024+(m&1023)
   if HI[h]<1e6:HI[h]+=dp*dp+1
   break
 TT[ky]=(dp,bs,2 if bs>=be else 3 if bs<=a0 else 1,bm)
 return bs
def P(p):
 a,b,q=p.split();B=W=K=0
 for i,c in enumerate(a):
  x=1<<i;B|=x*(c in'bB');W|=x*(c in'wW');K|=x*c.isupper()
 return B,W,K,0 if b=='b' else 1,int(q)
def I(n):return(int(n[1])-1)*4+((ord(n[0])-97)>>1)
def Q(t,K,sd):
 f=I(t[:2]);e=I(t[-2:]);c=0
 for i in range(0,len(t)-2,2):
  a=t[i:i+2];b=t[i+2:i+4]
  if abs(int(a[1])-int(b[1]))==2:
   A=I(a);B=I(b)
   c|=1<<((A+B)//2+((A>>2)&1))
 w=(not(K>>f)&1)and(e>=28 if sd==0 else e<4)
 return f|(e<<5)|(c<<10)|(1<<42 if w else 0)
def C(g):
 global NI,LM,AB
 B,W,K,sd,q=P(g['position'])
 D={Q(t,K,sd):t for t in g['legal_moves']}
 mv=G(B,W,K,sd)

 if len(mv)==1:return D[mv[0]]
 cl=400-g['plies']
 O(mv,K,sd,0,-1)
 bs=mv[0]
 for d in range(1,33):
  if len(TT)>5e5:TT.clear()
  LM=0 if d==1 else NB;NI=0;AB=False
  al=-MT-1;sc=[]
  for m in mv:
   B2,W2,K2,q2=Mk(B,W,K,sd,q,m)
   s=-S_(B2,W2,K2,sd^1,q2,1,d-1,-MT-1,-al,cl)
   if AB:break
   sc.append((s,m))
   if s>al:al=s
  if AB:break
  sc.sort(key=lambda x:-x[0])
  mv=[m for _,m in sc];bs=mv[0]
  if sc[0][0]>=MT-200:break
 return D[bs]
def post(p,b):
 with urlopen(Request(U+p,data=json.dumps(b).encode())) as x:return json.load(x)
while True:
 g=post('/game',{})
 if g['status']=='done':break
 while g['status']=='your_move':
  try:g=post('/move',{'game':g['game'],'move':C(g)})
  except Exception:
   try:g=post('/move',{'game':g['game'],'move':g['legal_moves'][0]})
   except Exception:break
