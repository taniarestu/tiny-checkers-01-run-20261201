import json,os,urllib.request as R,urllib.error as E
F="abcdefgh"
S=[[-1]*4 for _ in range(32)];J=[[-1]*4 for _ in range(32)];Y=[-1]*1024
for i in range(32):
 r=i>>2;f=(i&3)*2+(r&1)
 for d,(a,b) in enumerate(((1,-1),(1,1),(-1,-1),(-1,1))):
  x=r+a;y=f+b
  if 0<=x<8 and 0<=y<8 and not(x+y)&1:
   j=x*4+(y>>1);S[i][d]=j;x+=a;y+=b
   if 0<=x<8 and 0<=y<8 and not(x+y)&1:J[i][d]=x*4+(y>>1);Y[i*32+J[i][d]]=j
A=[0]*32;G=[0]*32;V=[4,5,8,12,17,24,34,0];C=[0,1,2,3,3,2,1,0]
for i in range(32):
 r=i>>2;f=(i&3)*2+(r&1);A[i]=V[r]+C[f];G[i]=C[r]+C[f]
def pc(x):return x.bit_count()
def ev(a,b,c,d):
 s=100*(pc(a)-pc(c))+300*(pc(b)-pc(d))
 for x,t,g in((a,A,1),(c,A,-1),(b,G,1),(d,G,-1)):
  while x:
   y=x&-x;x^=y;i=y.bit_length()-1;s+=g*t[i if g>0 else 31-i]
 if(b==0)!=(d==0):
  n=pc(c)if b else pc(a)
  if n<3:s+=(90-25*n)if b else-(90-25*n)
 return s
def cx(M,K,O,P,sd,i,kg,pa,cp,out):
 for d in range(4):
  if not kg and(d>1 if sd==0 else d<2):continue
  m=S[i][d];l=J[i][d]
  if m<0 or l<0 or not(O|P)>>m&1 or(M|K|O|P)>>l&1 or cp>>m&1:continue
  nm=pa+(l,)
  if(O>>m)&1:O2=O^(1<<m);P2=P
  else:O2=O;P2=P^(1<<m)
  if kg:M2=M;K2=K^(1<<i)|(1<<l)
  else:
   M2=M^(1<<i);K2=K
   if(sd==0 and l>=28)or(sd==1 and l<4):K2|=1<<l;out.append(nm);continue
   M2|=1<<l
  n0=len(out);cx(M2,K2,O2,P2,sd,l,kg,nm,cp|(1<<m),out)
  if len(out)==n0:out.append(nm)
def gn(a,b,c,d,sd):
 M,K,O,P=(a,b,c,d)if sd==0 else(c,d,a,b)
 o=[];x=M
 while x:
  y=x&-x;x^=y;i=y.bit_length()-1;cx(M,K,O,P,sd,i,0,(i,),0,o)
 x=K
 while x:
  y=x&-x;x^=y;i=y.bit_length()-1;cx(M,K,O,P,sd,i,1,(i,),0,o)
 if o:return o
 u=a|b|c|d
 for X,Q in((M,(0,1)if sd==0 else(2,3)),(K,range(4))):
  x=X
  while x:
   y=x&-x;x^=y;i=y.bit_length()-1
   for z in Q:
    l=S[i][z]
    if l>=0 and not u>>l&1:o.append((i,l))
 return o
def ap(a,b,c,d,sd,pa):
 M,K,O,P=(a,b,c,d)if sd==0 else(c,d,a,b)
 x=pa[0];y=pa[-1]
 if K>>x&1:K=K^(1<<x)|(1<<y)
 else:
  M^=1<<x
  if(sd==0 and y>=28)or(sd==1 and y<4):K|=1<<y
  else:M|=1<<y
 for u,w in zip(pa,pa[1:]):
  m=Y[u*32+w]
  if m>=0:
   if O>>m&1:O^=1<<m
   else:P^=1<<m
 return(M,K,O,P)if sd==0 else(O,P,M,K)
def ps(t):
 p=t.split();w=[0,0,0,0]
 for i,e in enumerate(p[0]):
  j="bBwW".find(e)
  if j>=0:w[j]|=1<<i
 return*w,0 if p[1]=='b' else 1,int(p[2])
def ms(pa):return ''.join(F[(s&3)*2+(s>>2&1)]+str(s//4+1)for s in pa)
def ic(pa):return len(pa)>1 and abs(pa[1]-pa[0])in(7,9)
T={};H={};N=[0];B=[0];W=10**5
class Z(Exception):pass
def cv(a,b,c,d,pa):
 v=0
 for u,w in zip(pa,pa[1:]):
  m=Y[u*32+w]
  if m>=0:v+=300 if(b|d)>>m&1 else 100
 return v
def ab(a,b,c,d,sd,q,dp,x,y,pl):
 N[0]+=1
 if N[0]>B[0]:raise Z
 if q>=40:return 0
 k=(a,b,c,d,sd,q);e=T.get(k)
 if e and e[0]>=dp:return e[1]
 mv=gn(a,b,c,d,sd)
 if not mv:return -W+pl
 if dp<=0 and not ic(mv[0]):
  s=ev(a,b,c,d);return s if sd==0 else -s
 x0=x;bs=-W;bmv=mv[0]
 mv.sort(key=lambda m:(-cv(a,b,c,d,m)-H.get(m,0)))
 for m in mv:
  s=-ab(*ap(a,b,c,d,sd,m),1-sd,0 if ic(m)else q+1,dp-1 if dp>0 else 0,-y,-x,pl+1)
  if s>bs:bs=s;bmv=m
  if s>x:x=s
  if x>=y:
   if not ic(m):H[m]=H.get(m,0)+dp*dp
   break
 if x0<bs<y:T[k]=(dp,bs,bmv)
 if len(T)>3e5:T.clear()
 return bs
def rt(a,b,c,d,sd,q):
 n=pc(a|b|c|d);B[0]=8000*(1+2*(n<9)+2*(n<17))
 mv=gn(a,b,c,d,sd)
 if len(mv)==1:return mv[0],0
 N[0]=0;bst=mv[0];bs=-W
 for dp in range(1,64):
  try:
   cs=-W;cur=bst
   for m in mv:
    s=-ab(*ap(a,b,c,d,sd,m),1-sd,0 if ic(m)else q+1,dp-1,-W,W,1)
    if s>cs:cs=s;cur=m
   bst=cur;bs=cs;mv.sort(key=lambda m:m!=bst)
  except Z:break
 return bst,bs
U=None
def pp(p,bo):
 try:
  with R.urlopen(R.Request(U+p,data=json.dumps(bo).encode()))as x:return json.load(x)
 except E.HTTPError:exit(9)
def ch(g):
 a,b,c,d,sd,q=ps(g["position"]);mv=gn(a,b,c,d,sd);L=g["legal_moves"]
 if{ms(m)for m in mv}!=set(L):return L[0]
 if len(mv)==1:return ms(mv[0])
 m,s=rt(a,b,c,d,sd,q)
 return"RS"if s<=-500 else ms(m)
if __name__=="__main__":
 U=os.environ["MAKEFUN_ENV_URL"]
 while True:
  g=pp("/game",{})
  if g["status"][0]=="d":break
  while g["status"][0]=="y":
   m=ch(g);h={"game":g["game"]}
   g=pp("/resign",h)if m=="RS" else pp("/move",h|{"move":m})
