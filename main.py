import os,json,urllib.request as u
S=[[q+(-5,-4,-4,-3,3,4,4,5)[d*2+q%8//4] if(q>3 if d<2 else q<28)and(q&7^7 if d&1 else q&7)else-1 for d in range(4)]for q in range(32)]
CR=[15<<28,15]
MP=tuple(ord(c)-50 for c in"0:6:333138858;;6:??<ADD?FHHH2220")
KP=tuple(5*(ord(c)-50) for c in"02312431245346533564354213421342")
EV=((MP,100,1),(KP,130,1),(MP,100,-1),(KP,130,-1))
MA=10**5;T={};N=[0,0,6000,(0,0)]
def jp(s0,s,k,ds,oc,th,tk,ms,cr):
 a=0
 for d in ds:
  if(m:=S[s][d])>=0 and th>>m&1 and(l:=S[m][d])>=0 and not oc>>l&1:
   a=1;t=tk|1<<m
   if not k and cr>>l&1:ms.append((s0|l<<5|1<<10,t))
   else:jp(s0,l,k,ds,oc&~(1<<m),th&~(1<<m),t,ms,cr)
 if not a and tk:ms.append((s0|s<<5,tk))
def gen(bm,bk,wm,wk,sd):
 us,th=(bm|bk,wm|wk)if sd==0 else(wm|wk,bm|bk)
 kg=bk|wk;oc=us|th;cr=CR[sd];ms=[];ps=[];cp=0
 m=us
 while m:
  b=m&-m;q=b.bit_length()-1;m^=b
  k=kg>>q&1;ds=(0,1,2,3)if k else((2,3)if sd==0 else(0,1));ps.append((q,k,ds))
  if any((v:=S[q][d])>=0 and th>>v&1 and(w:=S[v][d])>=0 and not oc>>w&1 for d in ds):cp=1
 if cp:
  for q,k,ds in ps:jp(q,q,k,ds,oc^(1<<q),th,0,ms,cr)
  if ms:return ms
 for q,k,ds in ps:
  ms+=[(q|t<<5|(cr>>t&1)*(1-k)<<10,0)for d in ds if(t:=S[q][d])>=0 and not oc>>t&1]
 return ms
def ev(bm,bk,wm,wk,sd):
 oc=bm|bk|wm|wk;s=mt=n=0
 for i,B in enumerate((bm,bk,wm,wk)):
  P,v,g=EV[i];m=B
  D=(0,1,2,3)if i&1 else((2,3)if i<2 else(0,1))
  while m:
   b=m&-m;q=b.bit_length()-1;m^=b
   s+=g*(v+P[q if g>0 else 31-q]);mt+=g*v;n+=1
   f=sum((w:=S[q][d])>=0 and not oc>>w&1 for d in D)
   s+=g*(f*(3-(i&1))-6*(f==0)*(1-(i&1)))
 s+=mt*(24-n)//96
 return s*(1-2*sd)
def ap(bm,bk,wm,wk,sd,p,c):
 f=p&31;t=p>>5&31;k=(bk|wk)>>f&1
 if sd==0:U=(bm|bk)&~(1<<f)|(1<<t);W=(wm|wk)&~c
 else:U=(bm|bk)&~c;W=(wm|wk)&~(1<<f)|(1<<t)
 kg=(bk|wk)&~c
 if k or p>>10&1:kg=kg&~(1<<f)|(1<<t)
 return U&~kg,kg&U,W&~kg,kg&W
def sr(bm,bk,wm,wk,sd,d,a,be,pl,q,py):
 N[0]+=1
 if N[0]>=N[2]:N[1]=1;return 0
 if q>=40 or py>=400:return 0
 ms=gen(bm,bk,wm,wk,sd)
 if not ms:return -MA+pl
 if d<=0 and not ms[0][1]:return ev(bm,bk,wm,wk,sd)
 if d<0:d=0
 key=(bm,bk,wm,wk,sd,q)
 e=T.get(key);ttm=e[3] if e else-1
 if e and e[0]>=d:
  if pl==0:N[3]=(e[3],e[4])
  if e[1]==1 or e[1]==2 and e[2]>=be or e[1]==3 and e[2]<=a:return e[2]
 kg=bk|wk
 ok=lambda mc:1<<30 if mc[0]==ttm else(1<<29)+100*mc[1].bit_count()+200*(mc[1]&kg).bit_count()+512*(mc[0]>>10&1)if mc[1] else 1<<28 if mc[0]>>10&1 else 0
 ms.sort(key=ok,reverse=1)
 a0=a;best=-10**9;bp=ms[0][0];bc=ms[0][1]
 for i,(p,c) in enumerate(ms):
  x,y,z,w=ap(bm,bk,wm,wk,sd,p,c)
  f=lambda d,a,b:-sr(x,y,z,w,sd^1,d,a,b,pl+1,0 if c else q+1,py+1)
  if i:
   r=d-1-(i>3 and d>2 and not(c or p>>10&1))
   sc=f(r,-a-1,-a)
   if not N[1] and a<sc<be:sc=f(d-1,-be,-a)
  else:sc=f(d-1,-be,-a)
  if N[1]:return 0
  if sc>best:best=sc;bp=p;bc=c
  if sc>a:a=sc
  if a>=be:break
 T[key]=(d,1+(best>=be)+2*(best<=a0),best,bp,bc)
 if len(T)>400000:T.clear()
 if pl==0:N[3]=(bp,bc)
 return best
def parse(pos):
 b,s,q=pos.split()
 Bd=[sum(1<<i for i in range(32)if b[i]==k)for k in'bBwW']
 return *Bd,s=='w',int(q)
def rootmoves(legal,bm,bk,wm,wk,sd):
 out={}
 for mv in legal:
  sq=[(int(b)-1)*4+(ord(a)-97)//2 for a,b in zip(mv[::2],mv[1::2])]
  c=sum(1<<((x+y+(x//4&1))//2) for x,y in zip(sq,sq[1:]) if abs(x//4-y//4)==2)
  f=sq[0];t=sq[-1];k=(bk|wk)>>f&1
  out[(f|t<<5|(CR[sd]>>t&1)*(1-k)<<10,c)]=mv
 return out
def choose(g):
 bm,bk,wm,wk,sd,q=parse(g["position"])
 legal=g["legal_moves"]
 if len(legal)==1:return legal[0]
 rm=rootmoves(legal,bm,bk,wm,wk,sd)
 np=(bm|bk|wm|wk).bit_count()
 N[2]=(6000,9000,12000)[(np>9)+(np>15)]
 N[0]=0;N[1]=0
 for d in range(1,65):
  N[1]=0
  sc=sr(bm,bk,wm,wk,sd,d,-10**9,10**9,0,q,g["plies"])
  if N[1]or sc>=MA-100:break
 return rm[N[3]]
def post(p,b):
 return json.load(u.urlopen(U+p,json.dumps(b).encode()))
def main():
 global U;U=os.getenv("MAKEFUN_ENV_URL")
 while 1:
  g=post("/game",{})
  if g["status"]=="done":break
  while g["status"]=="your_move":
   try:g=post("/move",{"game":g["game"],"move":choose(g)})
   except:g=post("/move",{"game":g["game"],"move":g["legal_moves"][0]})
if __name__=="__main__":main()
