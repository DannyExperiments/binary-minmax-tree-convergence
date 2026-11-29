"""Exact checks of the flux identity and small-round game recursion."""
from fractions import Fraction as F
from collections import Counter
from itertools import product
from random import Random

def J(x, i):
    return ((x(i-1)+x(i))/2)**2-x(i-1)

def half(x, i):
    return 1-(1-(x(i-1)+x(i))/2)**2

def rnd(x, i):
    return ((half(x,i)+half(x,i+1))/2)**2

r=Random(3295)
for _ in range(3000):
    a = {i: F(r.randrange(31),30) for i in range(-2,3)}
    x=a.__getitem__
    y=lambda i: half(x,i)
    c=(x(0)+x(1)+y(0)+y(1))/4
    assert rnd(x,0)-x(0)==(1-c)*J(x,1)-c*J(x,0)

def one_round(hist):
    ans=Counter()
    for leaves in product(hist,repeat=4):
        weight=hist[leaves[0]]*hist[leaves[1]]*hist[leaves[2]]*hist[leaves[3]]
        for a,b,c,d,e,f in product((-1,1),repeat=6):
            w=max(a+min(c+leaves[0],d+leaves[1]),b+min(e+leaves[2],f+leaves[3]))
            ans[w]+=weight
    return ans

hist=Counter({0:1})
x=lambda i:F(i>=0)
for n in (1,2,3):
    hist=one_round(hist)
    prev=x
    x=lambda i,prev=prev:rnd(prev,i)
    assert sum(hist.values()) == 2**(2**(2*n+1)-2)
    for i in range(-n-1,n+2):
        assert x(i)==F(sum(v for k,v in hist.items() if k<=2*i),sum(hist.values()))
print("3,000 rational flux checks and exact weighted enumeration for rounds 1–3 passed.")
