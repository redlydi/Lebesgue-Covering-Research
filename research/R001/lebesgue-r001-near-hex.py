"""Certificate for covers CONTAINED IN THE UNIT REGULAR PAL HEXAGON only.
Run with standard Python 3; no floating point or external packages."""
from fractions import Fraction as F
from functools import lru_cache
from math import factorial
S=10**22
G=10**8
N=180
M=12
D0=(5,7,9,11,13)
def ceildiv(a,b): return -((-a)//b)
def enc(lo,hi):
    return int(lo*S//1),int(-((-hi*S)//1))
def I(a,b=1):return enc(F(a,b),F(a,b))
def add(x,y):return x[0]+y[0],x[1]+y[1]
def neg(x):return -x[1],-x[0]
def sub(x,y):return add(x,neg(y))
def mul(x,y):
    v=[a*b for a in x for b in y]
    return min(v)//S,ceildiv(max(v),S)
def div(x,y):
    assert y[0]>0
    return mul(x,(S*S//y[1],ceildiv(S*S,y[0])))
def smaller(x,n):return x[0]//n,ceildiv(x[1],n)
def invatan(q):
    s=sum((F((-1)**i,(2*i+1)*q**(2*i+1)) for i in range(32)),F())
    return enc(s,s+F(1,65*q**65))
pi=sub(mul(I(16),invatan(5)),mul(I(4),invatan(239)))
@lru_cache(None)
def cospi(u):
    v=(F(u)+1)%2-1; x=mul(pi,enc(v,v)); xx=mul(x,x); a=out=I(1)
    for k in range(1,21):
        a=smaller(neg(mul(a,xx)),(2*k)*(2*k-1));out=add(out,a)
    assert 4**41*S<factorial(41)
    return out[0]-1,out[1]+1
def sinpi(u): return cospi(F(1,2)-u)
R=I(1,2)
def round_point(x,y):
    # q differs in sup-norm from (1-10^-6)p by less than 10^-7;
    # p and the closed radius-1/2 disk belong to the same cover.
    def rnd(a):
        u,v=mul(I(999999,1000000),a);z=(u*G)//S
        assert z*S<=u*G and v*G-z*S<=S*10
        return z
    return rnd(x),rnd(y)
def support(n,u):
    v=abs((u+F(1,n))%F(2,n)-F(1,n))
    r=div(I(1),mul(I(2),cospi(F(1,2*n))))
    return mul(r,cospi(v)) if v<=F(1,2*n) else sub(I(1),mul(r,cospi(F(1,n)-v)))
def polygon(n,k):
    a=F(1,2*n) if n%3==0 else F(1,6*n)
    f=sub(support(n,a),R);u=neg(f)
    v=div(sub(mul(R,f),sub(support(n,a+F(1,3)),R)),sinpi(F(1,3)))
    z=F(k,3);x=sub(mul(cospi(z),u),mul(sinpi(z),v));y=add(mul(sinpi(z),u),mul(cospi(z),v))
    r=div(I(1),mul(I(2),cospi(F(1,2*n))))
    pts=[]
    for j in range(n):
        b=z-a+F(2*j,n)
        cx=add(x,mul(r,cospi(b)));cy=add(y,mul(r,sinpi(b)))
        for i in range(M+1):
            g=b+1+F(2*i-M,2*M*n)
            pts.append(round_point(add(cx,cospi(g)),add(cy,sinpi(g))))
    return pts
def cvx(pts):
    pts=sorted(set(pts))
    def half(seq):
        a=[]
        for p in seq:
            while len(a)>=2:
                A,B=a[-2:]
                if (B[0]-A[0])*(p[1]-A[1])>(B[1]-A[1])*(p[0]-A[0]):break
                a.pop()
            a.append(p)
        return a[:-1]
    return half(pts)+half(reversed(pts))
def twice(h):return sum(x*v-y*u for (x,y),(u,v) in zip(h,h[1:]+h[:1]))
disk=[round_point(mul(R,cospi(F(2*j,N))),mul(R,sinpi(F(2*j,N)))) for j in range(N)]
base=cvx(disk+polygon(3,0))
# Physically attainable rotor, with t=(1-sqrt(3)/2,1-sqrt(3)/2,0).
L=F(1,3)
tau=sub(I(1),cospi(F(1,6)))
kap=sub(cospi(F(1,6)),R)
xx=neg(kap); yy=sub(R,kap)
tin=[tau,tau,I(0),neg(tau),neg(tau),I(0)]
sc=[(neg(R),R),(xx,yy),(yy,xx),(R,neg(R)),(neg(xx),neg(yy)),(neg(yy),neg(xx))]
@lru_cache(None)
def rvalue(q):
    u=F(q)%2;j=int(u//L);v=u-j*L; f=I(0);d=tin[j]
    def step(v,s,f,d):
        c=cospi(v);sn=sinpi(v)
        return add(s,add(mul(sub(f,s),c),mul(d,sn))),add(mul(sub(s,f),sn),mul(d,c))
    f,d=step(min(v,L/2),sc[j][0],f,d)
    return step(v-L/2,sc[j][1],f,d) if v>L/2 else (f,d)
@lru_cache(None)
def rcan(p,m,sg):
    r=[]
    f=rvalue(p)[0];g=rvalue(p+L)[0];tx=neg(f);ty=div(sub(mul(R,f),g),sinpi(L))
    for j in range(12*m):
        b=F(j,6*m);v,d=rvalue(b);h=add(R,v);co=cospi(b-p);si=sinpi(b-p)
        a,b0=add(tx,sub(mul(h,co),mul(d,si))),add(ty,add(mul(h,si),mul(d,co)))
        hp=add(R,smaller(mul(I(sg),sinpi(3*(b-p))),16));dp=smaller(mul(I(3*sg),cospi(3*(b-p))),16)
        ap,bp=sub(mul(hp,co),mul(dp,si)),add(mul(hp,si),mul(dp,co))
        r.append((add(mul(sub(I(1),eps),a),mul(eps,ap)),add(mul(sub(I(1),eps),b0),mul(eps,bp))))
    return r
def rpoints(p,k,mirror,m,sg=1):
    out=[]
    c=cospi(F(k,3));s=sinpi(F(k,3))
    for x,y in rcan(p,m,sg):
        if mirror:y=neg(y)
        out.append(round_point(sub(mul(c,x),mul(s,y)),add(mul(s,x),mul(c,y))))
    return out
eps=I(1,25)
T=F(16801,20000)
ds=list(map(F,[0,30,15,'7.5','22.5','3.75']))
target=ceildiv(F(str(T)).numerator*2*G*G,F(str(T)).denominator)
rows0={n:[polygon(n,k) for k in (range(2) if n==5 or n%3==0 else range(6))] for n in D0}
rowsrot={p:[rpoints(p/180,k,r,M) for r in [False,True] for k in range(6)] for p in ds}
# Global rotations by multiples 120 degrees fix the regular triangle, so the
# first pentagon need only take residues 0 and 1 mod 2. Regular 9-gon C3.
rows=[rows0[5],rows0[7]]
for p in ds[:2]:rows.append(rowsrot[p])
rows.extend([rows0[11],rows0[13],rows0[9]])
for p in ds[2:]:
    rows.append(rowsrot[p]); rows.append([rpoints(p/180,k,r,M,-1) for r in [False,True] for k in range(6)])
excl=0
sub=[1]*(len(rows)+1)
for i in reversed(range(len(rows))):sub[i]=len(rows[i])*sub[i+1]
calls=[0]*(len(rows)+1)
failed=[]
def check(j,h,ks):
    global excl
    calls[j]+=1
    if twice(h)>target:
        excl+=sub[j];return True
    if j==len(rows):
        failed.append((ks,twice(h)));return False
    return all(check(j+1,cvx(h+pts),ks+[k]) for k,pts in enumerate(rows[j]))
ok=check(0,base,[])
assert ok and excl==sub[0]
print('OK',ok,'target',T,'case count',excl,'/',sub[0], 'nodes',calls,failed)

