"""Interval certificate: finite part of the S^2 Neumann lattice inequality.

Claim certified: for every c=cos R in [0,1] and every integer 3<=K<=240,
    N_lat(B_K(c), c) >= K+1,   B_K(c)^2 = 2(1+c)(K+(1-c)/8)  (that is, W=K),
    N_lat(b,c) = sum_{|m|<=b} floor(g(|m|;b,c)+3/4),
    pi g(z;b,c) = (b/s) arg(bc + i s r) - z arg(zc + i r),  r=sqrt(b^2-z^2), s=sqrt(1-c^2).
g increases in b and decreases in c at fixed b, and B_K increases in c, so on [c1,c2]
g is bounded below by its value at (B_K(c1), c2).  Floats only choose the boxes and the
integers; each accepted inequality is re-proved in mpmath interval arithmetic.
On [0,C0] with K=l(l+1)/2 the pair m=+-l is an equality at c=0; there it is certified by
h(0)=0 and h'>0, h(c)=g(l;B_K(c),c)-1/4.
Usage: python3 cert_s2_neumann.py [Kmin Kmax]
"""
if not __debug__:
    raise SystemExit("refusing to run under python -O: every check here is an assert")
import ivsafe
import math, sys, time
from mpmath import iv
iv.prec = 80
C0 = 2.0**-9

def gf(z, b, c):
    r = math.sqrt(max(b*b-z*z, 0.0))
    if c == 1: return (r - z*math.atan2(r, z))/math.pi
    s = math.sqrt(1-c*c)
    return ((b/s)*math.atan2(s*r, b*c) - z*math.atan2(r, z*c))/math.pi

def giv(z, b, c):
    """enclosure of g at integer z, interval b, exact float c"""
    r = iv.sqrt(b*b-z*z)
    C = iv.mpf(c)
    at2 = iv.pi/2 if z*c == 0 else ivsafe.atan2(r, z*C)
    if c == 1: return (r - z*at2)/iv.pi
    s = iv.sqrt(1-C*C)
    at1 = iv.pi/2 if c == 0 else ivsafe.atan2(s*r, b*C)
    return ((b/s)*at1 - z*at2)/iv.pi

def BK(K, c):
    C = iv.mpf(c)
    return iv.sqrt(2*(1+C)*(K+(1-C)/8))

def hprime_positive(l):
    K = l*(l+1)//2
    c = iv.mpf([0, C0])
    q = iv.sqrt(iv.mpf(1)/4 + 2*K/(1-c))
    dq = K/(q*(1-c)**2)
    s = iv.sqrt(1-c*c)
    x = q*c/iv.sqrt(q*q-l*l)
    # arccos x >= (pi/2)(1-x) on [0,1] (arccos is concave there)
    ac = iv.pi/2*(1-x)
    return (ac*dq - iv.sqrt(q*q-l*l/(s*s))/s).a > 0

stats = dict(boxes=0, evals=0, minw=1.0)
def box(K, c1, c2, special):
    bf = math.sqrt(2*(1+c1)*(K+(1-c1)/8))
    need = K+1; picks = []
    for m in range(0, int(bf)+1):
        if m > bf-1e-9: continue
        mult = 1 if m == 0 else 2
        if special is not None and m == special:
            need -= 2; continue           # certified by h' > 0
        v = gf(m, bf, c2)+0.75
        k = math.floor(v-1e-9)
        if k >= 1: picks.append((m, k, mult))
    if sum(k*w for _, k, w in picks) < need: return False
    b = BK(K, c1)
    for m, k, _ in picks:
        stats['evals'] += 1
        if not (giv(m, b, c2) + iv.mpf(3)/4).a >= k: return False
    stats['boxes'] += 1; stats['minw'] = min(stats['minw'], c2-c1)
    return True

def cover(K):
    l = int(round((math.sqrt(8*K+1)-1)/2)); tri = l*(l+1)//2 == K
    if tri: assert hprime_positive(l), l
    assert box(K, 0.0, C0, l if tri else None) or (not tri and rec(K, 0.0, C0, 0)), K
    x = C0
    while x < 1:
        y = min(2*x, 1.0); assert rec(K, x, y, 0), (K, x, y); x = y

def rec(K, a, b, d):
    if d > 24: return False
    if box(K, a, b, None): return True
    m = (a+b)/2
    return rec(K, a, m, d+1) and rec(K, m, b, d+1)

if __name__ == '__main__':
    lo, hi = (int(sys.argv[1]), int(sys.argv[2])) if len(sys.argv) > 2 else (3, 240)
    t = time.time()
    for K in range(lo, hi+1): cover(K)
    print(f"CERTIFIED K={lo}..{hi}, all c in [0,1]:", stats)
    print(f"{time.time()-t:.1f}s", file=sys.stderr)
