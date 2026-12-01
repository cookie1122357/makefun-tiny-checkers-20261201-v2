import json,os,sys,urllib.request
U=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("MAKEFUN_ENV_URL is not set")
F="abcdefgh"
A=[[-1]*4 for _ in range(32)]
B=[[(-1,-1)]*4 for _ in range(32)]
for i in range(32):
 r,f=i//4,(i%4)*2+(i//4)%2
 for d,(x,y) in enumerate(((1,-1),(1,1),(-1,-1),(-1,1))):
  u,v=r+x,f+y
  if 0<=u<8 and 0<=v<8 and (u+v)%2==0:A[i][d]=u*4+v//2
  u,v=r+2*x,f+2*y
  if 0<=u<8 and 0<=v<8 and (u+v)%2==0:B[i][d]=((r+x)*4+(f+y)//2,u*4+v//2)
K=100000
G=15000
T={}
N=0
W=0
class E(Exception):pass
def j(b,i,p,t,c,o,s):
 v=0
 for d in (range(4) if p%2==0 else ((0,1) if s==0 else (2,3))):
  m,l=B[i][d]
  if m>=0 and b[l]==0 and b[m] and (b[m]-1)//2!=s:
   q=b[m];b[m]=0;b[i]=0;b[l]=p
   if (p==1 and l//4==7) or (p==3 and l//4==0):
    o.append((t+[l],c+[(m,q)]));b[l]=0;b[i]=p;b[m]=q;v=1;continue
   j(b,l,p,t+[l],c+[(m,q)],o,s);b[l]=0;b[i]=p;b[m]=q;v=1
 if not v and len(t)>1:o.append((t,c))
def g(b,s):
 c=[]
 for i,p in enumerate(b):
  if p and (p-1)//2==s:j(b,i,p,[i],[],c,s)
 if c:return c
 o=[]
 for i,p in enumerate(b):
  if p and (p-1)//2==s:
   for d in (range(4) if p%2==0 else ((0,1) if s==0 else (2,3))):
    t=A[i][d]
    if t>=0 and b[t]==0:o.append(([i,t],[]))
 return o
def e(b,s):
 t=0
 for i,p in enumerate(b):
  if p:
   f=(i%4)*2+(i//4)%2
   k=2 if f in (0,7) else 0
   if p==1:t+=100+3*(i//4)+(10 if i//4==6 else 0)+k
   elif p==2:t+=175+k
   elif p==3:t-=100+3*(7-i//4)+(10 if i//4==1 else 0)+k
   else:t-=175+k
 return t if s==0 else -t
def q(m,v):
 return sorted(m,key=lambda m:(0 if m==v else 1,-len(m[1]),-(m[0][-1]//4 in (0,7))))
def d(b,m):
 t,c=m
 z=b[:]
 p=z[t[0]]
 z[t[0]]=0
 for a,_ in c:z[a]=0
 z[t[-1]]=p+1 if (p==1 and t[-1]//4==7) or (p==3 and t[-1]//4==0) else p
 return z
def u(b,s,a,h,y):
 global N
 N+=1
 if N>G:raise E
 if y>20:return e(b,s)
 st=e(b,s)
 if st>=h:return h
 if st>a:a=st
 m=g(b,s)
 if not m:return -K+y
 if not m[0][1]:return a
 for z in m:
  r=-u(d(b,z),1-s,-h,-a,y+1)
  if r>a:
   a=r
   if a>=h:break
 return a
def f(b,s,n,a,h,y):
 global N
 N+=1
 if N>G:raise E
 k=(tuple(b),s,n)
 v=T.get(k)
 if v and v[0]>=n:return v[1]
 m=g(b,s)
 if not m:return -K+y
 if n<=0:return u(b,s,a,h,y)
 m=q(m,v[2] if v else None)
 w=-K
 x=m[0]
 for z in m:
  r=-f(d(b,z),1-s,n-1,-h,-a,y+1)
  if r>w:
   w,x=r,z
   if w>a:
    a=w
    if a>=h:break
 if len(T)>16384:T.clear()
 T[k]=(n,w,x)
 return w
def c(b,s,l):
 global N
 m=g(b,s)
 if len(m)==1:return m[0]
 w=m[0]
 for n in range(1,13):
  N=0
  try:
   z=None;r=-K
   for v in q(m,None):
    t=-f(d(b,v),1-s,n-1,-K,K,1)
    if t>r:r,z=t,v
   w=z
  except E:break
 return w
def p(a,o):
 r=urllib.request.Request(U+a,data=json.dumps(o).encode(),headers={"content-type":"application/json"})
 try:
  with urllib.request.urlopen(r,timeout=9) as s:return json.load(s)
 except urllib.error.HTTPError as x:sys.exit(f"{a}: HTTP {x.code} {x.read().decode(errors='replace')}")
def Y(i):return F[(i%4)*2+(i//4)%2]+str(i//4+1)
def h(t):
 return [{".":0,"b":1,"B":2,"w":3,"W":4}[c] for c in t.split()[0]]
while True:
 a=p("/game",{})
 if a["status"]=="done":break
 while a["status"]=="your_move":
  b=h(a["position"])
  s=0 if a["position"].split()[1]=="b" else 1
  m=c(b,s,a["legal_moves"])
  t="".join(Y(i) for i in m[0])
  if t not in a["legal_moves"]:
   W+=1
   t=a["legal_moves"][0]
  a=p("/move",{"game":a["game"],"move":t})
 print(f"game {a['game']}: {a['outcome']} by {a['reason']}",file=sys.stderr)
print(f"done: {a.get('wins')} won, {a.get('draws')} drawn, {a.get('losses')} lost; illegal-move fallbacks: {W}",file=sys.stderr)
