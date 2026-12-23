"""Interval certificate: S^3 Dirichlet caps, T in [0.99,T*].

(1) Encloses T*, the root of omega(T)=((pi/T)^2-1)^{3/2} V(T)/(6 pi)=1, V=2T-sin 2T
    (omega is strictly decreasing by a hand proof, so one sign change is enough).
(2) Tail: F(11,T)>0 on [0.99,T*], F(kappa,T)=8c/(3 pi kappa s)(kappa T/pi-3/4)^3
    + kappa (sin(2T)/4-T/6)/pi - 1/(9 sqrt 3);  F/kappa increases with kappa.
(3) Finite part: for each integer 2<=K<=188 and all T in [0.99,T*],
    N_ub(kappa_K(T)-0,T) <= K-1, where Weyl(kappa_K)=K and
    N_ub = [kappa T/pi] + sum_{l>=1}(2l+1)[g(l+1/2)+1/4]  (left limits).
    kappa_K decreases in T and g increases in kappa and T, so on [T1,T2] g is bounded
    above by its value at (kappa_K(T1),T2).
"""
if not __debug__:
    raise SystemExit("refusing to run under python -O: every check here is an assert")
import ivsafe
import math, sys, time
from mpmath import iv, mp, mpf
iv.prec = 100; mp.prec = 100
t0 = time.time()
V = lambda T: 2*T-iv.sin(2*T)
om = lambda T: iv.sqrt((iv.pi/T)**2-1)**3*V(T)/(6*iv.pi)
lo, hi = mpf('1.4519803'), mpf('1.4519804')
assert (om(iv.mpf(lo))-1).a > 0 and (om(iv.mpf(hi))-1).b < 0
while hi-lo > mpf(10)**-25:
    m = (lo+hi)/2; d = om(iv.mpf(m))-1
    if d.a > 0: lo = m
    elif d.b < 0: hi = m
    else: break
deg = iv.mpf([lo, hi])*180/iv.pi
print("T* in [%s, %s]" % (mp.nstr(lo, 22), mp.nstr(hi, 22)))
print("T* degrees in [%s, %s]" % (mp.nstr(mpf(deg.a), 20), mp.nstr(mpf(deg.b), 20)))
Tend = 1.45198032  # > T*
assert Tend > hi

def F(k, T):
    return 8*iv.cos(T)/(3*iv.pi*k*iv.sin(T))*(k*T/iv.pi-iv.mpf(3)/4)**3 \
        + k*(iv.sin(2*T)/4-T/6)/iv.pi - 1/(9*iv.sqrt(3))
n = 400; mn = 9
for i in range(n):
    a = 0.99+(Tend-0.99)*i/n; b = 0.99+(Tend-0.99)*(i+1)/n
    v = F(11, iv.mpf([a, b*(1+1e-15)])).a; assert v > 0; mn = min(mn, float(v))
print("tail: F(11,T) >= %.4f on [0.99,T*]" % mn)

def kapf(K, T): return math.sqrt(1+(6*math.pi*K/(2*T-math.sin(2*T)))**(2/3))
def kapiv(K, T):
    X = 6*iv.pi*K/V(iv.mpf(T))
    return iv.sqrt(1+ivsafe.exp(2*ivsafe.log(X)/3))
def gf(z, k, T):
    b = k*math.sin(T)
    if z >= b: return 0.0
    r = math.sqrt(b*b-z*z); c = math.cos(T)
    return (k*math.atan2(math.sin(T)*r, b*c)-z*math.atan2(r, z*c))/math.pi
def giv(z, k, T):
    T = iv.mpf(T); s = iv.sin(T); c = iv.cos(T); b = k*s; r = iv.sqrt(b*b-z*z)
    return (k*ivsafe.atan2(s*r, b*c)-z*ivsafe.atan2(r, z*c))/iv.pi
st = dict(boxes=0, evals=0, minw=1.0)
def box(K, T1, T2):
    k = kapf(K, T1)
    top = k*T2/math.pi; n0 = math.ceil(top+1e-12)-1; tot = n0   # n0 >= left limit count
    if tot > K-1: return False                          # the l=0 count alone
    picks = []; l = 1
    b = k*math.sin(T2)
    while l+0.5 < b+1e-6:
        g = gf(l+0.5, k, T2)+0.25; f = math.floor(g+1e-10)
        tot += (2*l+1)*f; picks.append((l, f)); l += 1
        if tot > K-1: return False
    kk = kapiv(K, T1)
    if not (kk*iv.mpf(T2)/iv.pi).b <= n0+1: return False
    lmax = l-1
    assert (kk*iv.sin(iv.mpf(T2))).b < lmax+1.5          # l>lmax contributes 0
    # g decreases in z, so floor(g+1/4)<=f need only be proved at the smallest l of each f
    seen = set()
    for l, f in picks:
        if f in seen: continue
        seen.add(f); st['evals'] += 1
        if (kk*iv.sin(iv.mpf(T2))).a <= l+0.5: return False
        if not (giv(l+iv.mpf(1)/2, kk, T2)+iv.mpf(1)/4).b < f+1: return False
    st['boxes'] += 1; st['minw'] = min(st['minw'], T2-T1)
    return True
def rec(K, a, b, d=0):
    if box(K, a, b): return True
    if d > 30: return False
    m = (a+b)/2
    return rec(K, a, m, d+1) and rec(K, m, b, d+1)
for K in range(2, 189):
    assert rec(K, 0.99, Tend), K
assert (iv.mpf(120)*iv.sqrt(iv.mpf(120))*V(iv.mpf(Tend))/(6*iv.pi)).b < 187   # kappa=11
print("CERTIFIED K=2..188 on [0.99, T*]:", st)
print("%.1fs" % (time.time()-t0), file=sys.stderr)
