import json,os,sys,urllib.request as u
U=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("no env")
F="abcdefgh"
def P(p,b):
 r=u.Request(U+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 try:
  with u.urlopen(r) as x:return json.load(x)
 except Exception as e:sys.exit(str(e))
S=[[]for _ in range(32)];J=[[]for _ in range(32)]
for i in range(32):
 f=(i%4)*2+(i//4)%2;r=i//4
 for a,c in((1,1),(-1,1),(1,-1),(-1,-1)):
  g,h=f+a,r+c
  if 0<=g<8 and 0<=h<8:
   d=h*4+g//2;S[i].append(d)
   g2,h2=f+2*a,r+2*c
   if 0<=g2<8 and 0<=h2<8:J[i].append((h2*4+g2//2,d))
def nm(i):return F[(i%4)*2+(i//4)%2]+str(i//4+1)
def jp(i,pa,bd,cp,s,c,p):
 r=i//4;far=7 if s>0 else 0;ex=0
 for d,m in J[i]:
  if bd[m]*s<0 and not bd[d] and (abs(p)==2 or (d//4-r)==2*s):
   ex=1;q=bd[:];q[m]=0;q[i]=0;q[d]=p
   if d//4==far and abs(p)==1:c.append((pa+[d],cp+(m,)))
   else:jp(d,pa+[d],q,cp+(m,),s,c,p)
 if not ex and len(pa)>1:c.append((pa,cp))
def gn(b,s):
 c=[]
 for i,p in enumerate(b):
  if p*s>0:jp(i,[i],b[:],(),s,c,p)
 if c:return c,1
 m=[]
 for i,p in enumerate(b):
  if p*s>0:
   for d in S[i]:
    if not b[d] and (abs(p)==2 or (d//4-i//4)==s):m.append(([i,d],()))
 return m,0
def ap(b,m):
 q=b[:];p=q[m[0][0]];q[m[0][0]]=0
 for x in m[1]:q[x]=0
 e=m[0][-1];q[e]=(2 if p>0 else -2) if abs(p)==1 and e//4==(7 if p>0 else 0) else p
 return q
def ev(b):
 t=0
 for i,p in enumerate(b):
  if p:
   r=i//4;f=(i%4)*2+(r&1);a=r if p>0 else 7-r
   v=(100 if abs(p)==1 else 130)+(a*5+4-abs(f-3) if abs(p)==1 else (3-abs(f-3))*2)+(3 if a==0 and abs(p)==1 else 0)
   t+=v if p>0 else -v
 return t
T={};N=[0];L=12000;K={}
class X(Exception):pass
def sr(b,s,d,a,bb):
 N[0]+=1
 if N[0]>L:raise X
 k=(tuple(b),s,d);e=T.get(k)
 if e and e[2]>=d:
  v,f=e[0],e[1]
  if f==0:return v
  if f==1 and v>=bb:return v
  if f==2 and v<=a:return v
 mv,cp=gn(b,s)
 if not mv:return-10000
 if d<=0 and not cp:
  v=s*ev(b);T[k]=(v,0,d,0);return v
 if e and e[3]:mv.sort(key=lambda m:m!=e[3])
 elif d in K:mv.sort(key=lambda m:m not in K[d])
 else:mv.sort(key=lambda m:(-len(m[1]),-(m[0][-1]//4==(7 if s>0 else 0))))
 a0=a;bs=-10**9;bm=0
 for m in mv:
  v=-sr(ap(b,m),-s,d-1 if d>0 else 0,-bb,-a)
  if v>bs:bs=v;bm=m
  if bs>a:a=bs
  if a>=bb:
   K[d]=[bm]+[x for x in K.get(d,[])if x!=bm][:1];break
 T[k]=(bs,1 if bs>=bb else 2 if bs<=a0 else 0,d,bm);return bs
def ch(pos,legal):
 if len(legal)==1:return legal[0]
 w=pos.split();b=[0]*32;D={'b':1,'B':2,'w':-1,'W':-2}
 for i,y in enumerate(w[0]):b[i]=D.get(y,0)
 s=1 if w[1]=='b' else -1
 mv,cp=gn(b,s);M={''.join(nm(x) for x in m[0]):m for m in mv}
 ok=[m for m in M if m in legal]
 if not ok:return legal[0]
 best=ok[0];sc={m:0 for m in ok};N[0]=0
 for d in(2,4,6,8,10,12):
  try:
   for m in ok:sc[m]=-sr(ap(b,M[m]),-s,d-1,-10**9,10**9)
   ok.sort(key=lambda m:-sc[m]);best=ok[0]
  except X:break
 return best
while True:
 g=P("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  g=P("/move",{"game":g["game"],"move":ch(g["position"],g["legal_moves"])})
 print(f"game {g['game']}: {g['outcome']} by {g['reason']}",file=sys.stderr)
print(f"done: {g.get('wins')} won, {g.get('draws')} drawn, {g.get('losses')} lost",file=sys.stderr)
