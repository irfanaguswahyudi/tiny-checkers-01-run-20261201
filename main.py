import json as j,os,urllib.request as u
BG=25000;A=(0,0,2,4,7,11,16,0);M=10**5
JB,JW,JK,SB,SW,SK=([[]for _ in range(32)]for _ in range(6))
MR=[];V1=[];V2=[];ST=[SK,SW,0,SB,SK]
for i in range(32):
 r=i//4;f=(i%4)*2+r%2
 for d,e in((1,1),(-1,1),(1,-1),(-1,-1)):
  g,h=f+d,r+e
  if 0<=g<8 and 0<=h<8:
   l=h*4+(g-h%2)//2;SK[i].append(l);(SB if e==1 else SW)[i].append(l)
   g2,h2=f+2*d,r+2*e
   if 0<=g2<8 and 0<=h2<8:
    m=l;l=h2*4+(g2-h2%2)//2;JK[i].append((m,l));(JB if e==1 else JW)[i].append((m,l))
 c=2*(2<=f<=5);MR.append(31-i);V1.append(100+A[r]+c+3*(r==0));V2.append(200+c+2*(2<=r<=5))
JT=[JK,JW,0,JB,JK];FT=[-1,0,0,7,-1]
def rec(b,s,i,p,t,c,o):
 J=JT[p+2][i]
 F=FT[p+2];j=0
 for m,l in J:
  if b[m]*s<0 and b[l]==0:
   j=1;v=b[m];b[i]=0;b[m]=0;b[l]=p
   if l//4==F:o.append((t+(l,),c+(m,)))
   else:rec(b,s,l,p,t+(l,),c+(m,),o)
   b[l]=0;b[m]=v;b[i]=p
 if not j and c:o.append((t,c))
def gen(b,s):
 c=[];q=[]
 for i,p in enumerate(b):
  if p*s>0:
   rec(b,s,i,p,(i,),(),c)
   S=ST[p+2][i]
   for l in S:
    if b[l]==0:q.append(((i,l),()))
 return c or q
def app(b,m):
 c=b[:];p=c[m[0][0]];c[m[0][0]]=0
 for x in m[1]:c[x]=0
 l=m[0][-1]
 if l//4==FT[p+2]:p=2 if p>0 else -2
 c[l]=p;return c
def evl(b,s):
 t=0
 for i,p in enumerate(b):
  if p:
   v=(V1[i] if p==1 else V2[i])if p>0 else(V1[MR[i]] if p==-1 else V2[MR[i]])
   t+=v if p>0 else -v
 return t*s
ND=[0];TT={};KL={};HS={}
class O(Exception):pass
def sr(b,s,d,a,e,p,x,n):
 ND[0]+=1
 if ND[0]>BG:raise O
 if n>=40:return 0
 if d<=0:return qs(b,s,a,e,n,p)
 k=(tuple(b),s,n,x);g=TT.get(k)
 if g and g[0]>=d:
  if g[1]==0:return g[2]
  if g[1]==1:a=max(a,g[2])
  else:e=min(e,g[2])
  if a>=e:return g[2]
 m=gen(b,s)
 if not m:return -M+p
 kl=KL.get(p,())
 def o(v):
  if g and v==g[3]:return 10000000
  if v in kl:return 9000000-kl.index(v)
  q=len(v[1])*10000+HS.get((v[0][0],v[0][-1]),0);w=b[v[0][0]]
  if w*w==1 and v[0][-1]//4==FT[w+2]:q+=5000
  return q
 m.sort(key=o,reverse=True)
 u=len(m)==1;bs=-M;bm=None;a0=a
 for v in m:
  w=u and x>0;c=d if w else d-1;y=x-1 if w else x
  z=-sr(app(b,v),-s,c,-e,-a,p+1,y,0 if v[1] else n+1)
  if z>bs:bs=z;bm=v
  if bs>a:a=bs
  if a>=e:
   if not v[1]:
    k2=KL.get(p,[])
    if v not in k2:KL[p]=([v]+k2)[:2]
    HS[(v[0][0],v[0][-1])]=HS.get((v[0][0],v[0][-1]),0)+d*d
   break
 f=2 if bs<=a0 else 1 if bs>=e else 0
 if abs(bs)<9e4 and(k not in TT or d>=TT[k][0]):TT[k]=(d,f,bs,bm)
 return bs
def qs(b,s,a,e,n,p):
 ND[0]+=1
 if ND[0]>BG:raise O
 if n>=40:return 0
 m=gen(b,s)
 if not m:return -M+p
 if not m[0][1]:return evl(b,s)
 m.sort(key=lambda v:-len(v[1]))
 bs=-M
 for v in m:
  z=-qs(app(b,v),-s,-e,-a,0,p+1)
  if z>bs:bs=z
  if bs>a:a=bs
  if a>=e:break
 return bs
def best(b,s,n,m):
 if not m:return None
 if len(m)==1:return m[0]
 TT.clear();KL.clear();HS.clear();ND[0]=0;bs=m[0];d=1
 while d<=40:
  try:
   o=[bs]+[v for v in m if v!=bs];cu=-M;cm=bs;a=-M
   for v in o:
    z=-sr(app(b,v),-s,d-1,-M,-a,1,2,0 if v[1] else n+1)
    if z>cu:cu=z;cm=v
    if cu>a:a=cu
   bs=cm;d+=1
  except O:bs=cm;break
 return bs
def ms(m):return "".join(chr(97+(i%4)*2+(i//4)%2)+str(i//4+1)for i in m[0])
def ps(p):
 a,b,c=p.split();return[[0,1,2,-1,-2][".bBwW".index(x)]for x in a],1 if b=="b" else -1,int(c)
U=os.environ["MAKEFUN_ENV_URL"]
def post(p,y):return j.load(u.urlopen(u.Request(U+p,j.dumps(y).encode()),timeout=9))
def P(g,v):return post("/move",{"game":g["game"],"move":v})
def choose(g,b,s,n):
 L=g.get("legal_moves")or[];G=gen(b,s)
 if set(ms(m)for m in G)!=set(L):return L[0]
 return ms(best(b,s,n,G))
def main():
 f=0
 while True:
  try:g=post("/game",{})
  except Exception:
   f+=1
   if f>2:return
   continue
  if g["status"]=="done":break
  while g.get("status")=="your_move":
   b,s,n=ps(g["position"]);v=choose(g,b,s,n)
   try:g=P(g,v);f=0
   except Exception:
    try:
     q=(g["game"],g["position"]);g=post("/game",{})
     if g.get("status")!="your_move":break
     if (g["game"],g["position"])==q:g=P(g,v)
     else:b,s,n=ps(g["position"]);v=choose(g,b,s,n);g=P(g,v)
     f=0
    except Exception:
     f+=1
     if f>2:return
     break
main()
