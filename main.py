import os,json
from urllib.request import urlopen
U=os.environ["MAKEFUN_ENV_URL"]
F="abcdefgh"
D=((1,-1),(1,1),(-1,-1),(-1,1))
def O(r,f):
 return r*4+(f-r%2)//2 if 0<=r<8 and 0<=f<8 and f%2==r%2 else -1
SJ=[];PM=[];PK=[];NM=[]
A=(0,2,5,9,14,20,28,0);C=(0,1,4,4,4,4,1,0);K=(5,2,0,0,0,0,0,0)
for s in range(32):
 r=s>>2;f=(s&3)*2+r%2
 SJ.append(tuple((O(r+a,f+b),O(r+2*a,f+2*b))for a,b in D))
 PM.append(A[r]+C[f]+K[r])
 PK.append((8 if 2<=r<=5 and 2<=f<=5 else 0)-(4 if f in(0,7)or r in(0,7)else 0))
 NM.append(F[f]+str(r+1))
SJ=tuple(SJ);PM=tuple(PM);PK=tuple(PK);NM=tuple(NM)
Z=[0,20000,0];T={};KL={}
def lb(m):return(m&-m).bit_length()-1
def dr(q,d):return(0,1,2,3)if q else((0,1)if d=='b'else(2,3))
def cr(k,f,d,t):return(not(k>>f)&1)and((d=='b'and t>=28)or(d=='w'and t<4))
def cp(b,w,k,d,s,q,p,c,o):
 e=w if d=='b'else b
 f=False
 for a in dr(q,d):
  m,l=SJ[s][a]
  if m<0 or l<0:continue
  if(e>>m)&1 and not((b|w)>>l)&1:
   f=True;n=1<<m;cn=cr(k,s,d,l)
   nk=(k&~(1<<s))&~n
   if q or cn:nk|=1<<l
   nb=(b&~(1<<s))|(1<<l)if d=='b'else b&~n
   nw=w&~n if d=='b'else(w&~(1<<s))|(1<<l)
   if cn:o.append((p+(l,),c+(m,)))
   elif not cp(nb,nw,nk,d,l,q,p+(l,),c+(m,),o):o.append((p+(l,),c+(m,)))
 return f
def gc(b,w,k,d):
 o=[];m=b if d=='b'else w
 while m:
  s=lb(m);m&=m-1;cp(b,w,k,d,s,bool((k>>s)&1),(s,),(),o)
 return o
def gq(b,w,k,d):
 o=[];m=b if d=='b'else w;v=b|w
 while m:
  s=lb(m);m&=m-1
  for a in dr((k>>s)&1,d):
   t=SJ[s][a][0]
   if t>=0 and not(v>>t)&1:o.append(((s,t),()))
 return o
def gm(b,w,k,d):
 c=gc(b,w,k,d)
 return c if c else gq(b,w,k,d)
def dm(b,w,k,v,d):
 p,c=v;f,t=p[0],p[-1];n=0
 for x in c:n|=1<<x
 q=(k>>f)&1
 if d=='b':b=(b&~(1<<f))|(1<<t);w&=~n
 else:w=(w&~(1<<f))|(1<<t);b&=~n
 k=(k&~(1<<f))&~n
 if cr(k,f,d,t)or q:k|=1<<t
 return b,w,k,len(c)
def ev(b,w,k,d):
 s=0;m=b
 while m:
  x=lb(m);m&=m-1;s+=300+PK[x]if(k>>x)&1 else 100+PM[x]
 m=w
 while m:
  x=lb(m);m&=m-1;s-=300+PK[x^28]if(k>>x)&1 else 100+PM[x^28]
 return s if d=='b'else-s
def od(t,v,b,w,k,d,p):
 def sc(m):
  q,c=m
  if t is not None and m==t:return 100000
  s=1000*len(c)
  if(k>>q[0])&1:s-=30
  f,tt=q[0],q[-1]
  if cr(k,f,d,tt):s+=500
  kk=KL.get(p)
  if kk and m in kk:s+=300
  return s
 return sorted(v,key=sc,reverse=True)
def sr(b,w,k,d,q,g,p,dp,a,be):
 Z[0]+=1
 if Z[0]>=20000:Z[2]=1;return 0
 if q>=40 or g+p>=400:return 0
 y=b|w<<32|k<<64|(d=='w')<<96|q<<97|(g+p)<<103
 e=T.get(y);t=e[3]if e else None
 if e and e[1]>=dp:
  s,_,f,_=e
  if f==0:return s
  if f==1 and s<=a:return s
  if f==2 and s>=be:return s
 o='w' if d=='b'else'b'
 c=gc(b,w,k,d)
 if c:v=c
 else:
  v=gq(b,w,k,d)
  if not v:return -100000+p
  if dp<=0:return ev(b,w,k,d)
 v=od(t,v,b,w,k,d,p)
 bs=-10**9;bm=v[0];al=a
 for m in v:
  nb,nw,nk,nc=dm(b,w,k,m,d)
  s=-sr(nb,nw,nk,o,0 if nc else q+1,g,p+1,dp-1,-be,-al)
  if Z[2]:return 0
  if s>bs:bs=s;bm=m
  if bs>al:al=bs
  if al>=be:
   if not c:
    kk=KL.get(p,(None,None))
    if m!=kk[0]:KL[p]=(m,kk[0])
   break
 f=0
 if bs<=a:f=1
 elif bs>=be:f=2
 if len(T)>3e5:T.clear()
 T[y]=(bs,dp,f,bm)
 return bs
def rt(b,w,k,d,q,g=0):
 T.clear();Z[0]=0;Z[2]=0
 v=gm(b,w,k,d)
 if not v:return None,-100000
 o='w' if d=='b'else'b'
 bm=v[0];bs=0;dp=1
 while dp<=40 and not Z[2]:
  Z[2]=0
  z=od(bm,v,b,w,k,d,0)
  cb=None;cs=-10**9;al=-10**9
  for m in z:
   nb,nw,nk,nc=dm(b,w,k,m,d)
   s=-sr(nb,nw,nk,o,0 if nc else q+1,g,1,dp-1,-10**9,-al)
   if Z[2]:break
   if s>cs:cs=s;cb=m
   if s>al:al=s
  if not Z[2] and cb is not None:bm,bs=cb,cs
  dp+=1
 return bm,bs
def ps(t,y):
 with urlopen(U+t,json.dumps(y).encode())as x:return json.load(x)
while True:
 g=ps("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  p=g["position"].split();b=w=k=0
  for i,ch in enumerate(p[0]):
   if ch!='.':
    if ch in 'bB':b|=1<<i
    else:w|=1<<i
    if ch.isupper():k|=1<<i
  d=p[1];q=int(p[2]);v=gm(b,w,k,d);gp=g["plies"]
  if len(v)==1:mv,sc=v[0],0
  else:mv,sc=rt(b,w,k,d,q,gp)
  if sc<=-1500 and bin(b|w).count('1')<=10 and gp>=20:
   g=ps("/resign",{"game":g["game"]});continue
  g=ps("/move",{"game":g["game"],"move":''.join(NM[s]for s in mv[0])})
