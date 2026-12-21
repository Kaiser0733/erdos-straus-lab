"""Effective fixed-row bounds in T-three-effective-finiteness.md.

Returns conservative integer inclusive bounds on N,W,D,abs(a),abs(b),C,L.
No search is performed. Python 3 standard library only.
"""
from dataclasses import dataclass
from math import isqrt
import argparse

@dataclass(frozen=True)
class Bounds:
    n: int
    row: str
    k: int
    h: int
    Q: int
    J: int
    N: int
    W: int
    D: int
    abs_a: int
    C: int
    abs_b: int
    L: int

def select(n, row):
    if n < 0 or row not in ("e0","e1","ehi") or (n == 0 and row != "e0"):
        raise ValueError("n must be nonnegative; only e0 permits n=0")
    if row == "e0":
        return 6*n+2, 8*n+2
    if row == "e1":
        return 6*n+1, 4*n
    return 2*n+2, 1

def bounds(n,row):
    k,h=select(n,row)
    Q=3**k
    J=3**(3*k-2)
    top=10**6 * 5**5 * 3**(6*h) * Q**6 * J**3 * (J+2)**8
    bottom=128**6
    N=max(8*J,(top+bottom-1)//bottom)
    W=(J+2)**2 * N
    D=3**h * W**2
    a_sq=80 * J * Q**2 * N * W**2
    C=(1+D)*a_sq
    return Bounds(n,row,k,h,Q,J,N,W,D,isqrt(a_sq),C,isqrt(16*C),isqrt(144*C))

if __name__ == "__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("row",choices=("e0","e1","ehi"))
    parser.add_argument("n",type=int)
    parser.add_argument("--exact",action="store_true")
    args=parser.parse_args()
    ans=bounds(args.n,args.row)
    if args.exact:
        print(ans)
    else:
        print(f"row {ans.row}, n={ans.n}: t <= {ans.N.bit_length()-1}")
        print(f"Inclusive bound bit lengths for |a|, C, |b|, L: "
              f"{ans.abs_a.bit_length()}, {ans.C.bit_length()}, "
              f"{ans.abs_b.bit_length()}, {ans.L.bit_length()}.")
