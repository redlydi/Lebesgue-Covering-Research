"""Exact interval certificate for the rational mirror-symmetric octagon.

No dependencies beyond Python 3's standard library. Run: python3 verify_chiral_octagon.py
The five H_j are independently constructed from the two Fourier modes.
"""
from fractions import Fraction as F
from math import comb

def cmul(z,w):
    return z[0]*w[0]-z[1]*w[1], z[0]*w[1]+z[1]*w[0]

def hpoly(j):
    coeff = [0]*11
    for n in (3,5):
        e=(1,0)
        for _ in range(abs(n*j)):
            e=cmul(e,(132,85 if j>=0 else -85))
        if n==5:
            e=cmul(e,(1,-1))
        for k in range(2*n+1):
            t=(e[0],-e[1],-e[0],e[1])[k%4]*comb(2*n,k)*157**(10-abs(n*j))
            for l in range(5-n+1):
                coeff[k+2*l]+=t*comb(5-n,l)
    return coeff

def sgnpoly(P,a,b,d):
    # Numerator interval from rational interval Horner evaluation on [a/d,b/d].
    lo=hi=P[-1]
    pw=1
    for v in reversed(P[:-1]):
        pw*=d
        z=(lo*a,lo*b,hi*a,hi*b)
        lo,hi=min(z)+pw*v,max(z)+pw*v
    return 1 if lo>0 else -1 if hi<0 else 0

def check():
    if F(132,157)**2+F(85,157)**2!=1:
        raise ArithmeticError("angle")
    A=F(5,17)+(F(85,132)+F(10199,22440))/2
    if A!=F(37849,44880):
        raise ArithmeticError("area")
    h2m,hm,h0,hp,h2p=map(hpoly,range(-2,3))
    G=[]; up=[]; vp=[]; um=[]; vm=[]
    for i in range(11):
        g=24649*(h2p[i]+h2m[i])-20398*h0[i]
        u=82896*hp[i]-69696*h0[i]-24649*(h2p[i]-h2m[i])
        v=82896*hm[i]-69696*h0[i]+24649*(h2p[i]-h2m[i])
        D=82896*157**10*(comb(5,i//2) if i%2==0 else 0)
        G.append(g)
        up.append(5*u-2*D); vp.append(5*v-2*D)
        um.append(5*u+2*D); vm.append(5*v+2*D)
    counts=[0,0,0]; maxdepth=0
    def cell(a,b,d,k):
        nonlocal maxdepth
        maxdepth=max(maxdepth,k)
        if sgnpoly(G,a,b,d):
            counts[0]+=1
        elif sgnpoly(up,a,b,d)==sgnpoly(vp,a,b,d)==1:
            counts[1]+=1
        elif sgnpoly(um,a,b,d)==sgnpoly(vm,a,b,d)==-1:
            counts[2]+=1
        else:
            if k>=22:
                raise ArithmeticError("unresolved cell")
            cell(2*a,a+b,2*d,k+1)
            cell(a+b,2*b,2*d,k+1)
    cell(-1,1,1,0)
    if counts!=[26,5,0] or maxdepth!=10:
        raise ArithmeticError((counts,maxdepth))
    d=F(1,250)
    delta=F(5,17)*d-F(132,85)*d*d
    print("PASS:",sum(counts),"leaves; depth",maxdepth,"; counts",counts)
    print("area:",A,"; one-sided repair lower bound:",A+delta)
    print("equal-slant repair lower bound:",A+2*delta)

if __name__=="__main__":
    check()

