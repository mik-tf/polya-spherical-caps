"""Exact symbolic checks (sympy) of the algebraic identities quoted in paper.md.

y=cot^2 r, k=m^2, Q=q^2-m^2, L=lambda-m^2=Q-1/4, t=L-k*y>0 on the Neumann range.
"Positive" below means: every coefficient of the expanded polynomial is positive.
Usage: python3 symbolic_identities.py
"""
if not __debug__:
    raise SystemExit("refusing to run under python -O: every check here is an assert")
from sympy import (Rational as R, Poly, diff, expand, factor, fraction, simplify, symbols)
y, k, Q, L, t, x = symbols('y k Q L t x', positive=True)
w, T = symbols('w T', positive=True)
D1sq = lambda F: diff(F, y)**2*4*y*(1+y)**2                       # (dF/dr)^2
D2 = lambda F: diff(F, y, 2)*4*y*(1+y)**2 + diff(F, y)*2*(1+y)*(1+3*y)  # d2F/dr2
liou = lambda P: D2(P**R(-1, 4))*P**R(-3, 4)
pos = lambda e, *v: all(c > 0 for c in Poly(expand(e), *v).coeffs())

def ok(name, cond):
    print(('ok   ' if cond else 'FAIL ')+name); assert cond

# Dirichlet
P = Q-k*y
eD = (P+(1+y)/4)/P+liou(P)-1
eDf = (y+1)*(Q**2+4*Q*k*y+2*Q*k+3*k**2*y)/(4*(Q-k*y)**3)
ok('eps_D formula', simplify(eD-eDf) == 0)
# Neumann: p=s(lambda-m^2/s^2), v=s u', h=v/sqrt(p)
Pn = L-k*y; PP = Pn+R(1, 4); p = Pn/(1+y)**R(1, 2)
eN = factor(simplify((Pn+D2(p)/(2*p)-R(3, 4)*D1sq(p)/p**2)/PP+liou(PP)-1))
A = expand(simplify((-eN).subs(L, t+k*y)*t**2*(4*t+1)**3))
print('   A(t,k,y) =', Poly(A, y).as_expr())
ok('eps_N=-A/(t^2(4t+1)^3), A positive', pos(A, t, k, y))
B = expand(simplify((-diff(eN, y)).subs(L, t+k*y)*t**3*(4*t+1)**4))
ok('d eps_N/dy=-B/(t^3(4t+1)^4), B positive', pos(B, t, k, y))
e0 = eN.subs(y, 0)
ok('eps_N(0)', simplify(e0+(12*L**2+8*L*k+3*L+4*k)/(L*(4*L+1)**2)) == 0)
eD0 = eDf.subs(y, 0).subs(Q, L+R(1, 4))
n = simplify((1-(1+e0)*(L+R(1, 4))/L*(1+eD0))*L**2*(4*L+1)**3)
ok('1-(1+eps_N0)(Q/L)(1+eps_D0) numerator', simplify(n-(16*L**4+24*L**3+48*L**2*k+9*L**2+16*L*k**2+20*L*k+L+8*k**2+2*k)) == 0)
# Gamma-ratio recursions, F(x)^2=x Gamma(x+1/4)^2/Gamma(x+3/4)^2
ok('F(x+1)^2/F(x)^2 num-den=1/16', expand((x+1)*(x+R(1, 4))**2-x*(x+R(3, 4))**2) == R(1, 16))
ok('H(x)/H(x+1) den-num=16x^2+16x+9', expand((4*x+3)**2*(x+1)*(16*x**2+1)-(4*x+1)**2*x*(16*(x+1)**2+1)-(16*x**2+16*x+9)) == 0)
# S^3 last block
ok('S^3 last block', expand(R(4, 3)*w**3-4*(w-R(1, 2))**2-w/3-R(4, 3)*(w-R(1, 2))*(w-1)*(w-R(3, 2))) == 0)
print('ALL IDENTITIES VERIFIED')
