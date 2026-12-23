"""Pass 3 spot check, independent of every other script here (floating point, not a proof).
Rayleigh-Ritz eigenvalues of caps in the basis sin^l(r) P_j^(a,0)(t), compared with W(lambda)
directly. No phase function, no Ferrers function, no lattice count."""
import numpy as np
from scipy.special import eval_jacobi, roots_legendre
from scipy.linalg import qr, svdvals
pi = np.pi; X, WT = roots_legendre(160)

def spectrum(n, R, bc, top, nb=34):
    """Sorted eigenvalues <= top (with multiplicity) of the cap of radius R in S^n, n=2,3."""
    r = R*(X+1)/2; w = WT*R/2*np.sin(r)**(n-1); c = np.cos(R)
    t = 2*(np.cos(r)-c)/(1-c)-1; dt = -2*np.sin(r)/(1-c); out = []; l = 0
    while True:
        a = l+(n-2)/2; j = np.arange(nb)[None, :]; T = t[:, None]
        p = eval_jacobi(j, a, 0, T); dp = (j+a+1)/2*np.where(j > 0, eval_jacobi(np.maximum(j-1, 0), a+1, 1, T), 0)
        if bc == 'D': dp = dp*(1+T)+p; p = p*(1+T)
        sl = (np.sin(r)/np.sin(r).max())**l
        u = sl[:, None]*p; du = sl[:, None]*(l*(np.cos(r)/np.sin(r))[:, None]*p+dt[:, None]*dp)
        ang = np.sqrt(l*(l+n-2))/np.sin(r)
        _, Rm = qr(np.sqrt(w)[:, None]*u, mode='economic')
        S = np.vstack([np.sqrt(w)[:, None]*du, (np.sqrt(w)*ang)[:, None]*u])
        ev = np.sort(svdvals(np.linalg.solve(Rm.T, S.T).T)**2); ev = ev[ev <= top]
        if len(ev) == 0: return np.sort(np.array(out))
        out += list(np.repeat(ev, (2 if l else 1) if n == 2 else 2*l+1)); l += 1

def worst(n, R, bc, top):
    """D: max of N_D(lam)-W(lam). N: max of W(lam)-N_N(lam-). Pólya holds up to top iff <= 0."""
    e = spectrum(n, R, bc, top); W = (1-np.cos(R))*e/2 if n == 2 else (2*R-np.sin(2*R))*np.maximum(e, 0)**1.5/(6*pi)
    k = np.arange(1, len(e)+1); d = k-W if bc == 'D' else W-(k-1)
    i = d[1:].argmax()+1 if bc == 'N' else d.argmax()
    return d[i], i+1, e[i], len(e)

if __name__ == '__main__':
    d2r = pi/180; Ts = 1.4519803178707286
    for bc in 'DN':
        for deg in (5, 30, 60, 85, 89, 90, 91):
            R = deg*d2r; top = min(900., 900/np.sin(R)**2); v = worst(2, R, bc, top)
            print(f"S2 {bc} R={deg:3d}  worst={v[0]:+.6f} at k={v[1]} lam={v[2]:.4f} n={v[3]}  -c/8={-np.cos(R)/8:+.6f}")
    for name, T in (('30', 30*d2r), ('60', 60*d2r), ('83', 83*d2r), ('T*', Ts), ('84', 84*d2r)):
        v = worst(3, T, 'D', 400.); print(f"S3 D T={name:>3s}  worst={v[0]:+.9f} at k={v[1]} lam={v[2]:.6f} n={v[3]}  (pi/T)^2-1={(pi/T)**2-1:.6f}")
