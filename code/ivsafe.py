"""Padded interval functions. mpmath 1.2.1's iv.atan2, iv.exp and iv.log can miss the true value by about
one unit in the last place (Pass 3 found this by random tests), so their endpoints are widened here by the
relative amount 2^(16-prec), 65536 units in the last place. Interval +, -, *, /, integer powers, sqrt, sin,
cos are used as shipped. Call after setting iv.prec."""
from mpmath import iv
def pad(v):
    e = iv.mpf(2)**(16-iv.prec); return v*iv.mpf([(1-e).a, (1+e).b])
atan2 = lambda y, x: pad(iv.atan2(y, x))
exp = lambda x: pad(iv.exp(x))
log = lambda x: pad(iv.log(x))
