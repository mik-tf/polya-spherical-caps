"""Pass 3 floating-point tests of the separate steps (not a proof): closed form (3.2), integrals (3.1),
Props 4.1/4.2 against Rayleigh-Ritz radial counts, the Gamma formula of Step 4, the grid version of
(6.3) and of 7.3, and the enclosure property of the interval functions the certificates use."""
if not __debug__:
    raise SystemExit("refusing to run under python -O: every check here is an assert")
import random
import numpy as np
import ivsafe
from math import floor, pi, cos, sin, sqrt, atan2
from mpmath import mp, iv, mpf, gamma, legenp, legenq, diff, quad
from rayleigh_ritz_check import spectrum
random.seed(3); mp.dps = 30

def g(z, q, R):
    b, c, s = q*sin(R), cos(R), sin(R)
    if z >= b: return 0.
    r = sqrt(b*b-z*z); return (b/s*atan2(s*r, b*c)-z*atan2(r, z*c))/pi

e1 = e2 = 0
for _ in range(12):                                        # (3.2) by direct quadrature, and (3.1)
    R = random.uniform(.1, pi/2); q = random.uniform(1, 30); z = random.uniform(.02, .98)*q*sin(R)
    lo = mp.asin(mpf(z)/q); th = quad(lambda u: 2*u*mp.sqrt(max(0, q*q-z*z/mp.sin(lo+u*u)**2)), [0, mp.sqrt(R-lo)])
    e1 = max(e1, abs(th/mp.pi-g(z, q, R))); b = q*sin(R); f = lambda t: b*mp.sin(t)
    e2 = max(e2, abs(quad(lambda t: g(float(f(t)), q, R)*b*mp.cos(t), [0, mp.pi/2])/(q*q*(1-cos(R))/4)-1),
             abs(quad(lambda t: 2*f(t)*g(float(f(t)), q, R)*b*mp.cos(t), [0, mp.pi/2])/(q**3*(2*R-sin(2*R))/(6*pi))-1))
print("(3.2) max error", mp.nstr(e1, 3), " (3.1) max rel error", mp.nstr(e2, 3)); assert e1 < 1e-9 and e2 < 1e-9

e = 0
for m in (0, .5, 1, 2, 3.5):                               # phi'(pi/2) = Wronskian/(A^2+B^2) at x=0
    for q in (m+.3, m+1.1, m+6.7):
        nu = mpf(q)-.5; A = lambda x: legenp(nu, -m, x, type=2); B = lambda x: 2/mp.pi*legenq(nu, -m, x, type=2)
        x = mpf('1e-12'); a, bb = A(x), B(x)               # d/dr=-d/dx at pi/2
        ph = abs(A(x)*diff(B, x, h=mpf('1e-10'))-B(x)*diff(A, x, h=mpf('1e-10')))/(a*a+bb*bb)
        xs = [(q+m)/2, (q-m)/2]; G = 2*np.prod([gamma(t+.75)/gamma(t+.25) for t in xs]); e = max(e, abs(ph/G-1))
print("Gamma formula max rel error", mp.nstr(e, 3)); assert e < 1e-6

bad = n = 0                                                # Props 4.1, 4.2 through radial counts
def radial(nd, R, bc, top):
    ev, cnt = np.unique(np.round(spectrum(nd, R, bc, top), 7), return_counts=True); return ev, cnt
for R in (.2, .7, 1.2, 1.5, pi/2):
    for bc, nd in (('D', 2), ('N', 2), ('D', 3)):
        top = 500/sin(R)**2; ev = spectrum(nd, R, bc, top)
        for lam in np.random.default_rng(1).uniform(.5, .98*top, 400):
            q = sqrt(lam+(.25 if nd == 2 else 1)); N = (ev <= lam).sum(); ms = np.arange(0, int(q)+2)
            if bc == 'D': L = sum((2*floor(g(m, q, R)+.25)-(m == 0)*floor(g(0, q, R)+.25)) if nd == 2 else (2*m+1)*floor(g(m+.5, q, R)+.25) for m in ms); ok = N <= L
            else: L = sum(2*floor(g(m, q, R)+.75)-(m == 0)*floor(g(0, q, R)+.75) for m in ms if m <= q*sin(R)); ok = N >= L
            if R == pi/2 and bc == 'D': ok = ok and N == L
            n += 1; bad += not ok
print(f"phase bounds summed over m: {n} energies, {bad} violations"); assert bad == 0

def lat2(K, c):
    s = sqrt(1-c*c); b = sqrt(2*(1+c)*(K+(1-c)/8)); q = b/s; R = atan2(s, c)
    return sum((1 if m == 0 else 2)*floor(g(m, q, R)+.75+1e-12) for m in range(int(b)+1))
mi = min(lat2(K, c)-K-1 for K in range(3, 241) for c in np.linspace(0, .999, 60)); print("grid (6.3): min N_lat-(K+1) =", mi); assert mi >= 0
def lat3(K, T):
    k = sqrt((6*pi*K/(2*T-sin(2*T)))**(2/3)+1)
    return sum((2*l+1)*floor(g(l+.5, k, T)+.25-1e-12) for l in range(int(k*sin(T))+1))
mx = max(lat3(K, T)-K+1 for K in range(2, 189) for T in np.linspace(.99, 1.45198031787, 60)); print("grid 7.3: max N_lat-(K-1) =", mx); assert mx <= 0

iv.prec = 80; mp.prec = 300; miss = 0                      # enclosure test at random points of random boxes
I = lambda a, b: iv.mpf([min(a, b), max(a, b)])
for _ in range(40000):
    a, w = random.uniform(.001, 3), random.choice([0, 1e-20, 1e-6, .3]); x = mpf(a)+mpf(w)*random.random(); X = I(a, mpf(a)+mpf(w))
    c, v = random.uniform(-1, 2), random.choice([0, 1e-6, .3]); y = mpf(c)+mpf(v)*random.random(); Y = I(c, mpf(c)+mpf(v))
    for f, h in ((iv.sin(X), mp.sin(x)), (iv.cos(X), mp.cos(x)), (iv.sqrt(X), mp.sqrt(x)), (ivsafe.log(X), mp.log(x)), (ivsafe.exp(Y), mp.exp(y)), (ivsafe.atan2(X, Y), mp.atan2(x, y)), (X**3, x**3), (X/(X+1), x/(x+1))):
        miss += not (mpf(f.a) <= h <= mpf(f.b))
print("interval enclosure misses:", miss, "of 320000"); assert miss == 0
