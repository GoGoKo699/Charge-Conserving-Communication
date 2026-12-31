from math import comb, exp, pi, sqrt
def ratio(q,k):
    v=[0]+[1]*(k-1)
    for a in range(q):
        u=v+[min(1<<a, v[-1]+1)]
        v=[0]+[u[i-1]+u[i+1] for i in range(1,k)]
    return v[1]/comb(q,q//2)
for c in (.5,1.,2.):
    v=ratio(1600,int(40*c))
    f=1+2*sum((-1)**i*exp(-2*c*c*i*i) for i in range(1,30))
    g=sqrt(2*pi)/c*sum(exp(-pi*pi*(i+.5)**2/(2*c*c)) for i in range(30))
    assert abs(f-g)<1e-12 and abs(v-f)<.025
    print(c,round(v,5),round(f,5))
