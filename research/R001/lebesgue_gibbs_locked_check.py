from fractions import Fraction as Q
import math
N=8192
B=10**22
def atan_alt(z,terms):
    q=sum(((-1)**k*z**(2*k+1)/(2*k+1) for k in range(terms)),Q(0))
    return q, abs(z)**(2*terms+1)/(2*terms+1)
a,ea=atan_alt(Q(1,5),36)
b,eb=atan_alt(Q(1,239),10)
pi0=16*a-4*b
pierr=16*ea+4*eb
assert pierr<Q(1,10**43)
P=Q(round(pi0*10**38),10**38)
assert abs(pi0-P)+pierr<Q(1,10**37)
def cs(x):
    k=round(x/(2*P))
    assert abs(k)<=6
    x=x-2*k*P
    assert abs(x)<Q(16,5)
    z=-x*x
    v=Q(1);c=v
    w=x; s=w
    for j in range(1,26):
        v*=z/((2*j-1)*(2*j))
        w*=z/((2*j)*(2*j+1))
        c+=v;s+=w
    # Taylor through degrees 50/51, including phase-reduction error.
    assert Q(16,5)**51/math.factorial(51)+Q(20,10**37)<Q(1,8*B)
    return (round(c*B),round(s*B))
def step(x,y):
    a,b=x;c,d=y
    return ((a*c-b*d)//B,(a*d+b*c)//B)
z={k:cs(2*k*P/N) for k in (1,3,5)}
ps=[Q(s,10**8) for s in (-1661606,105617097,210216244,312497659,419776362,524375509)]
def F(p):
    C=(B,0);H=cs(3*p);V=cs(5*p)
    total=0
    for j in range(N):
        total+=max(0,10*C[0],20*H[0]+V[1])
        C=step(C,z[1]);H=step(H,z[3]);V=step(V,z[5])
    v=2*P*total/(10*B*N)
    e=Q(416,8)*(Q(44,7)/N)**2+Q(1,10**12)
    return v-e,v+e
for k,p in enumerate(ps):
    assert abs(p-k*P/3)<Q(18,1000)-Q(1,10**35)
    G=2*cs(3*p)[1]+Q(1,10)*cs(5*p)[0]
    assert abs(G)/B+Q(3,B)<Q(1,10**7)
    a,b=F(p)
    assert a>Q(50961,10000)
    print(k,'midpoint approximate',float((a+b)/2))
a,b=F(Q(9,8))
assert b<Q(509593,100000)
print('test midpoint approx',float((a+b)/2))
print('PASS: all six locked centers >5.09610, competitor <5.09593')
