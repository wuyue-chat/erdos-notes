"""Independent finite checks. Python 3 standard library only. Optional local OEIS b-file."""
import csv, math, sys
from pathlib import Path
from collections import Counter
root=Path(__file__).resolve().parent
def factors(a):
    f=[];d=2
    while d*d<=a:
        while a%d==0:f.append(d);a//=d
        d+=1
    if a>1:f.append(a)
    return f
def check_table():
    with (root/'A1000000000.csv').open() as f:
        rows=[(int(r['u']),int(r['least_n'])) for r in csv.DictReader(f)]
    us=[u for u,n in rows]
    assert sorted(set(us))==us and us[-1]<10**9
    counts=Counter()
    for u,n in rows:
        fs=factors(u)
        assert len(fs)>=2 and n<fs[0]
        counts[len(fs)]+=1
        a=1
        for i in range(1,n+1):
            a=(a*i)%u
            assert (a==u-1)==(i==n)
    print('1073: verified least witnesses:',len(rows),sorted(counts.items()))
    if len(sys.argv)>1:
        ref=[int(line.split()[1]) for line in Path(sys.argv[1]).read_text().splitlines() if line.strip() and not line.startswith('#')]
        assert max(ref)>=10**9 and [u for u in ref if u<10**9]==us
        print('OEIS prefix matches')
def check_chains(N=250000):
    sp=list(range(N+2))
    for i in range(2,math.isqrt(N+1)+1):
        if sp[i]==i:
            for j in range(i*i,N+2,i):
                if sp[j]==j:sp[j]=i
    height={2:1,3:1}; parent={};mins={1:2}
    for p in range(5,N+1,2):
        if sp[p]!=p:continue
        f=[];a=p+1
        while a>1:
            if sp[a]>3:f.append(sp[a])
            a//=sp[a]
        if not f:height[p]=1;continue
        q=max(f,key=height.get)
        height[p]=height[q]+1;parent[p]=q
        mins.setdefault(height[p],p)
        path=[p]
        while path[-1] in parent:path.append(parent[path[-1]])
        path.reverse()
        mult=[(b+1)//a for a,b in zip(path,path[1:])]
        B=math.log2(path[0]-1)+sum(math.log2(m/2) for m in mult)
        assert math.log2(p-1)+1e-9>=B+len(mult)
        runs=[];i=0
        while i<len(mult):
            if mult[i]!=2:i+=1;continue
            j=i
            while j<len(mult) and mult[j]==2:j+=1
            runs.append((i,j));i=j
        for t in range(1,1+max([b-a for a,b in runs],default=0)):
            M=math.prod(q for q in range(3,t+2) if sp[q]==q and q-1+max(0,q.bit_length()-3)<=t and len({pow(2,h,q) for h in range(q-1)})==q-1)
            last=None
            for a,b in runs:
                if b-a<t:continue
                assert (path[a]-1)%M==0 and (path[b]-1)%M==0
                if last is not None:
                    D=0
                    for m in mult[last:a]:D=m*D+m-2
                    assert D>0 and D%M==0 and D<math.prod(mult[last:a])
                last=b
            H=sum(b-a>=t for a,b in runs)
            assert H*math.log2(M)<=B+sum(b-a for a,b in runs if b-a<t)+sum(m>2 for m in mult)+1e-8
    print('1055: primes tested:',len(height),'class minima:',mins)
def weights():
    from decimal import Decimal as D, getcontext
    getcontext().prec=55
    w=lambda k:D(k).ln().ln()/D(k).ln()
    a=w(16)/w(15);t=-a.ln()/(1+a)
    print('1203: weights:',*[float(w(i)) for i in [14,15,16]])
    print('delta:',2-(-t).exp()-(a*t).exp())
    assert w(14)<w(16)<w(15)
    # Rigorous lower bound on the Artin constant by bounding the omitted tail.
    import fractions
    Q=fractions.Fraction
    prod=math.prod(1-Q(1,p*(p-1)) for p in range(2,10001) if factors(p)==[p])
    assert prod*(1-Q(1,10000))>Q(3738,10000)
def check_neighbors():
    n=3292556075636676682386137
    K=math.ceil(math.log(n)**3)
    k=120000
    assert K==179920 and K/2<k<=K
    for sign,p,q in [(-1,100000000003,32925560755379),(1,100000005011,32925559106467)]:
        assert n+sign*k==p*q and K**2+1<p<=K**3 and p<q
        assert factors(p)==[p] and factors(q)==[q]
    print('430, 463, 680: both factorizations verified')
if __name__=='__main__':
    check_table();check_chains();weights();check_neighbors()
