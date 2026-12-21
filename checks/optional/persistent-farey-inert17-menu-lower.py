"""Exact finite checker for the inert-17 rational-menu lower bounds.

Run with CPython 3.10+ and asserts enabled. Pass the path to
pointwise-verify_inert17.py if it is not in this directory.
This imports only its complete polynomial-lift sieve.
"""
from importlib.util import module_from_spec, spec_from_file_location
from math import gcd, lcm
from fractions import Fraction
from pathlib import Path
import sys

assert __debug__
source = (Path(sys.argv[1]) if len(sys.argv)>1 else
          Path(__file__).with_name('pointwise-verify_inert17.py'))
spec = spec_from_file_location('main_inert17_sieve', source)
mod = module_from_spec(spec)
spec.loader.exec_module(mod)
solve = mod.solve

M = 4084080
EXPECTED = {
    2: [1461769,1833049,2090089,2461369,3095401,3723721],
    3: [231001,2681449],
    6: [168169,539449,825049,2395849,3052729],
    7: [353809,602281,639409,1010689,1801801,2173081,2210209,2458681,
        2581489,2867089,3943801,4029481],
    8: [416641,419329,1053361,1681681,1901761,1987441,2273041,3843841,3875089],
    10: [48049,3503809],
}

def is_internal(d, m):
    while (g:=gcd(d,m))>1:
        d//=g
    return d==1

def high_masks(r, cutoff, m=M):
    periods=[d for d in range(1,cutoff+1) if is_internal(d,m)]
    L=lcm(*periods)
    all_mask=(1<<L)-1
    rows=[(d,j) for d in periods for j in range(d) if solve(r+m*j,d*m)]
    maximal=[(d,j) for d,j in rows if not any(d%e==0 and j%e==i for e,i in rows if d>e)]
    bits=[(all_mask//((1<<d)-1))<<j for d,j in maximal]
    return L,bits,len(rows)

def relaxed_cover(k,allow,L,lowden,low_rows=(),tail_den=None):
    all_mask=(1<<L)-1
    residue_masks={}
    def refined(z,count,m):
        if count==L:
            return True
        if not low_rows or tail_den is None:
            return True
        missing=L-count
        tail=Fraction(L,tail_den)
        if m*tail>=missing:
            return True
        gains=[tail]*m
        counts={}
        for d,j in low_rows:
            g=gcd(L,d)
            key=(g,j%g)
            if key not in counts:
                if key not in residue_masks:
                    residue_masks[key]=(all_mask//((1<<g)-1))<<(j%g)
                counts[key]=L//g-(z&residue_masks[key]).bit_count()
            gain=Fraction(counts[key]*g,d)
            if gain>tail:
                gains.append(gain)
        gains.sort(reverse=True)
        return sum(gains[:m])>=missing
    def dfs(choices,m,z):
        count=z.bit_count()
        if count*lowden+m*L>=L*lowden and refined(z,count,m):
            return True
        if m<1 or not choices:
            return False
        gains=[((v&~z).bit_count(),v) for v in choices]
        gains=[gv for gv in gains if gv[0]*(tail_den or lowden)>L]
        gains.sort(reverse=True)
        largest=[gv for gv in gains[:m] if gv[0]*lowden>L]
        if (count+sum(a for a,_ in largest))*lowden+(m-len(largest))*L<L*lowden:
            return False
        for i,(_,v) in enumerate(gains):
            if dfs([w for _,w in gains[i+1:]],m-1,z|v):
                return True
        return False
    return dfs(allow,k,0)

for min_k, classes in EXPECTED.items():
    for r in classes:
        L,bits,_=high_masks(r,16)
        assert L==720720
        assert not relaxed_cover(min_k-1,bits,L,17),(r,min_k)

for r in (48049,3503809):
    L,bits,hit_count=high_masks(r,24)
    assert L==12252240
    assert hit_count=={48049:78,3503809:55}[r]
    assert not relaxed_cover(12,bits,L,25),r
    low=[(d,j) for d in range(25,61) if is_internal(d,M)
         for j in range(d) if solve(r+M*j,d*M)]
    assert len(low)=={48049:424,3503809:296}[r]
    assert not relaxed_cover(13,bits,L,25,low_rows=low,tail_den=61),r
    print('marginal replay',r,flush=True)

    if r==3503809:
        assert not relaxed_cover(15,bits,L,25,low_rows=low,tail_den=61),r

def audit_pair_inputs(r,q,wanted):
    """Check selected lower bounds on refined progression menus.

    If the first successful lift index is d and some residue at that d fails,
    the original support-density proof gives a lower bound of d+1 formulas.
    The threshold is at least 1/5 and every new slope is a multiple of M.
    """
    out=[]
    for residue,max_den in wanted:
        j=next(j for j in range(q) if (r+M*j)%q==residue)
        n=r+M*j
        for d in range(1,max_den):
            assert not any(solve(n+q*M*h,d*q*M) for h in range(d)),(r,q,residue,d)
        lifts=[h for h in range(max_den) if solve(n+q*M*h,max_den*q*M)]
        assert 0<len(lifts)<max_den,(r,q,residue,lifts)
        out.append((residue,max_den+1))
    return out

for r, q23_choice in [(48049,2),(3503809,2)]:
    assert audit_pair_inputs(r,19,[(4,3),(5,5)])==[(4,4),(5,6)]
    assert audit_pair_inputs(r,23,[(q23_choice,3)])==[(2,4)]

# Stronger refined-progression lower bounds, by the same internal-cover/CRT
# argument applied only up to eight formulas (no external saturation).
w={19:{4:9,5:9},23:{2:8},29:{1:9},31:{5:2}}
for r in (48049,3503809):
    for q,values in w.items():
        for a,needed in values.items():
            j=next(j for j in range(q) if (r+M*j)%q==a)
            n=r+M*j
            if needed==2:
                assert not solve(n,q*M)
            else:
                L,bits,_=high_masks(n,16,q*M)
                assert not relaxed_cover(needed-1,bits,L,17),(r,q,a,needed)

# w[q][a] lower-bounds formulas on the q-lift at P=a. A saturated
# q-group put t formulas in one +/- pair each. Outside h stay available
# but cannot cover any entire q-lift (internal-cover/CRT).
for k in (9,10,11,12,13,14,15):
    for q,values in w.items():
        n_pairs=(q-1)//2
        for t in range(n_pairs,k+1):
            h=k-t
            needed=sum(max(1,values.get(a,1)-h,values.get(q-a,1)-h)
                       for a in range(1,n_pairs+1))
            assert needed>t,(q,k,t,h,needed)
print("36 rows: exact relaxed internal lower bounds at cutoff 16;")
print("both hard classes: internal k=12 excluded at cutoff 24, external saturation excluded;")
print("internal k=13 excluded on both; k=15 also excluded on 3,503,809. Lower bounds 14 and 16.")
