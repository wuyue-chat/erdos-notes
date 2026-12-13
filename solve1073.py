"""Enumerate composite u < X dividing some n!+1. Python 3, numpy, numba, gmpy2."""
import sys,math,time,csv
from pathlib import Path
import numpy as np
import gmpy2 as g
from numba import njit
@njit
def least(ps,s):
    a=np.zeros(s+1,dtype=np.int64)
    for p in ps:
        r=1
        for n in range(2,p):
            r=r*n%p
            if r==p-1 and a[n]==0: a[n]=p
    return a
def primes(lo,hi,base):
    flags=np.ones(hi-lo+1,dtype=bool)
    for p in base:
        p=int(p)
        if p*p>hi:break
        flags[max(p*p-lo,(-lo)%p)::p]=False
    return np.flatnonzero(flags)+lo
def prod(arr):
    if len(arr)<64:return math.prod(map(g.mpz,arr),start=g.mpz(1))
    j=len(arr)//2
    return prod(arr[:j])*prod(arr[j:])
def split(v,ps):
    if v<=1:return
    if v<2**64 and g.is_prime(v):yield int(v);return
    if len(ps)<32:
        for p in ps:
            if v%int(p)==0:yield int(p)
        return
    j=len(ps)//2
    l=g.gcd(v,prod(ps[:j]))
    yield from split(l,ps[:j])
    yield from split(v//l,ps[j:])
def run(X):
    assert 100<=X<=10**10
    s=math.isqrt(X-1)
    sieve=np.ones(s+1,dtype=bool)
    sieve[:2]=False
    for i in range(2,math.isqrt(s)+1):
        if sieve[i]:sieve[i*i::i]=False
    base=np.flatnonzero(sieve)
    a=least(base,s)
    work=[]
    for n,p in enumerate(a):
        if not p:continue
        p=int(p)
        b=(X-1)//p
        if n<20:b=min(b,(math.factorial(n)+1)//p)
        if b>=p:work.append((b,n,p))
    work.sort()
    print('s, cases, max B',s,len(work),work[-1][0],flush=True)
    out={}
    # Share each block primorial among nearby cutoffs. Extra factors are filtered.
    lo=2; blocks=[]; total=g.mpz(1)
    for i,(b,n,p) in enumerate(work):
        while lo<=b:
            hi=min(work[-1][0],lo+min(2000000,max(2048,lo//4)))
            ps=primes(lo,hi,base)
            z=prod(ps)
            total*=z; blocks.append((lo,ps,z));lo=hi+1
        N=g.fac(n)+1
        v=g.gcd(total,N)
        assert v%p==0
        if v==p and N%(p*p):continue
        factors=[]
        for low,ps,z in blocks:
            if low>b or v==1:break
            if v<2**64 and g.is_prime(v):
                factors.append(int(v));break
            part=g.gcd(v,z)
            factors.extend(split(part,ps));v//=part
        assert min(factors)==p
        ds=[1]
        for q in factors:
            if q>b:continue
            old=ds.copy();power=q
            while power<X and N%power==0:
                for d in old:
                    u=d*power
                    if u>=X:continue
                    ds.append(u)
                    if u!=q:out[u]=min(n,out.get(u,n))
                power*=q
        if i%2000==0:print(i,b,len(out),flush=True)
    return out
if __name__=='__main__':
    T=time.monotonic()
    X=int(sys.argv[1]) if len(sys.argv)>1 else 10**9
    out=run(X)
    with Path(__file__).with_name('A'+str(X)+'.csv').open('w',newline='') as f:
        w=csv.writer(f);w.writerow(['u','least_n']);w.writerows(sorted(out.items()))
    for x in sorted(set([10**i for i in range(2,11)]+[2*10**8,X])):
        if x<=X:print(x,sum(u<x for u in out))
    print('seconds',time.monotonic()-T)
