"""Interval checks of the numerical constants in the analytic part (b>=20) of S^2 Neumann,
and of the T<=0.99 constant for S^3 Dirichlet."""
if not __debug__:
    raise SystemExit("refusing to run under python -O: every check here is an assert")
import ivsafe
from mpmath import iv
iv.prec = 80
I = iv.mpf; pi = iv.pi
asin = lambda x: ivsafe.atan2(x, iv.sqrt(1-x*x))
g1 = lambda z: (iv.sqrt(1-z*z)-z*ivsafe.atan2(iv.sqrt(1-z*z), z))/pi   # disc profile, b=1
z = I('0.7342'); assert (z*z+z-4/pi).a > 0
assert (20*g1(z)-I(3)/4).a > 0; print("20*g1(0.7342) =", 20*g1(z))
u = I('0.8783'); assert (20*g1(u)-I(1)/4).a > 0                     # so x_0/b >= 0.8783
eta1 = 4/pi*asin(u); kap = ivsafe.log(3)/4-I(3)/16
zs = I('1.1'); assert (zs/2-zs*asin(zs/20)/pi-I(1)/2).a > 0         # z* <= 1.1
Es = zs*zs/pi/iv.sqrt(400-zs*zs)
tot = 2*kap*eta1-I(1)/8-Es*(1+Es)/2
print("kappa0 =", kap, " eta(1/4)/c >=", eta1, " E*/c <=", Es, "\ncoefficient of c >=", tot)
assert tot.a > 0
T = I('0.99'); d = iv.sin(2*T)/(4*T)-I(1)/6-1/(9*iv.sqrt(3))
print("S^3, T=0.99 slack =", d); assert d.a > 0
print("ALL CONSTANTS CERTIFIED")
