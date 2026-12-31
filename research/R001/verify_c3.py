from math import isqrt

# Exact branch-and-bound of translations and rational rotation parameter.
S = 1 << 28
l3 = isqrt(3*S*S)
l5 = isqrt(5*S*S)
R3 = S*S//l3
R5 = isqrt((5*S*S-l5*S)//10)
c1 = R5*(l5-S)//(4*S)
c2 = -(R5*(l5+S)//(4*S))
s2 = (l5-S)//4
P = [(R5,0),(c1,S//2),(c2,s2),(c2,-s2),(c1,-S//2)]
Q = [(R3,0),(-R3//2,S//2),(-R3//2,-S//2)]
for px,py in [(S//2,0),(l3//4,S//4),(S//4,l3//4)]:
    for j in range(4):
        Q.append((px,py))
        px,py=-py,px

def hull2(pts):
    pts=sorted(set(pts))
    def chain(it):
        q=[]
        for p in it:
            while len(q)>=2:
                a,b=q[-2],q[-1]
                if (b[0]-a[0])*(p[1]-a[1])>(b[1]-a[1])*(p[0]-a[0]):
                    break
                q.pop()
            q.append(p)
        return q
    v=chain(pts)[:-1]+chain(reversed(pts))[:-1]
    return sum(a*d-b*c for (a,b),(c,d) in zip(v,v[1:]+v[:1]))

def points(X,Y,U):
    pts=Q[:]
    den=S*S+U*U
    cc=S*S-U*U
    ss=2*S*U
    for px,py in P:
        a=(cc*px-ss*py)//den+X
        b=(ss*px+cc*py)//den+Y
        pts.extend([(a,b),
                    ((-a*S-l3*b)//(2*S),(l3*a-b*S)//(2*S)),
                    ((-a*S+l3*b)//(2*S),(-l3*a-b*S)//(2*S))])
    return pts

def go(TAR=846):
    stack=[(0,0,S//16,S//8,S//8,S//16)]
    nodes=leaves=0
    while stack:
        X,Y,U,dx,dy,du=stack.pop()
        nodes+=1
        d=isqrt(dx*dx+dy*dy)+1+(9*du+7)//8+24
        if 1000*hull2(points(X,Y,U))>2*TAR*(S+2*d)**2:
            leaves+=1
            continue
        if min(dx,dy,du)<=4:
            raise RuntimeError("unproved box")
        if max(dx,dy)*8<9*du:
            v=[(X,Y,U+s*(du//2),dx,dy,du//2) for s in (-1,1)]
        elif dx>=dy:
            v=[(X+s*(dx//2),Y,U,dx//2,dy,du) for s in (-1,1)]
        else:
            v=[(X,Y+s*(dy//2),U,dx,dy//2,du) for s in (-1,1)]
        stack.extend(v)
    print("PASS",nodes,leaves)

if __name__=="__main__":
    go()
