"""Diagnostic comparisons by integer displacement and matrix propagation."""
from ring import *
import numpy as np
import mpmath as mp
from scipy.linalg import expm

mp.mp.dps=55
rows=json.loads(Path('examples.json').read_text())
S,v,m,*_=rows[0]
S=mp.mpf(S);v=mp.mpf(v)
a=m*v
kp=a/(1-mp.exp(-S/a))
km=kp-a
# The difference of two independent Poisson variables has a Skellam law.
def weight(x):
    return mp.exp(-kp-km)*(kp/km)**(mp.mpf(x)/2)*mp.besseli(abs(x),2*mp.sqrt(kp*km))

vals=[(j,weight(j)) for j in range(-500,501)]
e=sum(v*abs((j%(2*m))-m)/m for j,v in vals)
need(abs(1-sum(v for _,v in vals))<mp.mpf('1e-30'))
r=check(rows[0])[0]
need(abs(float(e)-float(r.mid()))<float(r.rad())+1e-15)
print('direct displacement error',mp.nstr(e,17))

for n in [4,5,11,14,32,49,67,80]:
    for c in [0.7,1.,1.3]:
        b=7.0
        pp=n*c/(-np.expm1(-b/(n*c)))
        mm=pp-n*c
        I=np.eye(2*n)
        U=expm(pp*np.roll(I,1,axis=1)+mm*np.roll(I,-1,axis=1)-(pp+mm)*I)
        z=np.r_[np.ones(n),np.zeros(n)]
        prob=(z@(U@z)+(1-z)@(U@(1-z)))/(2*n)
        E=error(R(b),R(c),n,n-1)
        need(abs(float(E.mid())-prob)<float(E.rad())+1e-10)
print('24 matrix comparisons')

# Verify both concave-function derivatives independently by finite precision differentiation.
P=lambda x:(1+mp.erf(x/mp.sqrt(2)))/2
p=lambda x:mp.exp(-x*x/2)/mp.sqrt(2*mp.pi)
def H(s,x):
    z=mp.sqrt(2)*mp.erfinv(2*x-1)
    a=mp.sqrt(s/(1-s))
    return mp.quad(lambda y: p(y)*(1-2*P(y*a)),[-mp.inf,z])
mp.mp.dps=40
for S,x in [('0.02','0.04'),('0.16','0.7'),('0.5','0.1'),('0.75','0.6'),('0.95','0.43')]:
    s=mp.mpf(S);x=mp.mpf(x);a=mp.sqrt(s/(1-s))
    z=mp.sqrt(2)*mp.erfinv(2*x-1)
    t=(H(s+mp.mpf('1e-8'),x)-H(s-mp.mpf('1e-8'),x))*mp.mpf('5e7')
    d=(2*H(s,x)-H(s,x-mp.mpf('1e-8'))-H(s,x+mp.mpf('1e-8')))*mp.mpf('1e16')
    need(abs(t-p(z)*p(a*z)/mp.sqrt(s*(1-s)))<mp.mpf('1e-11'))
    need(abs(d-2*a*p(a*z)/p(z))<mp.mpf('1e-11'))
print('10 derivative comparisons')
