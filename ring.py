"""Check a finite biased ring with exact budget S, speed v and half-size m."""
import json,sys
from pathlib import Path
from fractions import Fraction as F
from flint import arb as R,ctx
ctx.prec=150

def need(q):
    if not q:raise ValueError('invalid or insufficient ring bound')

def real(x):
    need(type(x) is str)
    try:r=F(x)
    except (ValueError,ZeroDivisionError):raise ValueError('invalid fraction')
    return R(r.numerator)/r.denominator

def error(S,v,m,K):
    need(type(m) is type(K) is int and 1<=K<m and S>0 and v>0)
    p=R.pi()
    a=m*v
    traffic=a/(S/(2*a)).tanh()
    eps=R(1)/2
    for k in range(1,K+1,2):
        y=p*k/m
        s=(y/2).sin()
        eps+=(-2*traffic*s*s).exp()*(a*y.sin()).cos()/(m*m*s*s)
    tail=(-4*v*v*(K+1)**2/S).exp()/2
    return eps+R(0,tail.upper())

def check(row,verbose=False):
    need(type(row) is list and len(row)==6)
    b,u,m,K,l,h=row
    S=real(b);v=real(u);lo=real(l);hi=real(h)
    need(lo>0 and hi>lo)
    eps=error(S,v,m,K)
    gap=S*(2/R.pi().sqrt()-eps*S.sqrt())
    need(eps>0 and eps<1 and gap>lo and gap<hi)
    if verbose:print('S',b,'sites',2*m,'error',eps.str(13),'scaled improvement',gap.str(12))
    return eps,gap

def verify(rows,verbose=False):
    need(type(rows) is list and rows)
    for d in rows:check(d,verbose)

if __name__=='__main__':
    verify(json.loads(Path(sys.argv[1] if len(sys.argv)>1 else 'examples.json').read_text()),True)
