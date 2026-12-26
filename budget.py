import json
import numpy as np
from scipy.linalg import expm
from scipy.special import owens_t,ndtr,ndtri
from numpy.polynomial.legendre import leggauss
import mpmath as mp
mp.mp.dps=65
rows=json.load(open('examples.json'))
for S,v,m,K,lo,hi in rows:
    S,v=mp.mpf(S),mp.mpf(v)
    u=m*v
    kp=u/(1-mp.exp(-S/u));km=kp-u
    # Discrete sign characteristic function without a sine-square substitution.
    prob=mp.mpf('.5')
    for j in range(1,min(m+1,3*K+1),2):
        z=mp.exp(mp.pi*mp.j*j/m)
        U=mp.exp(kp*(z-1)+km*(z**(-1)-1))
        D=(1-z**m)**2/((2*m)*(1-z))
        prob+=mp.re(U)*abs(D)**2*(mp.mpf('.5') if j==m else 1)
    Y=S*(2/mp.sqrt(mp.pi)-prob*mp.sqrt(S))
    print('S',int(S),mp.nstr(Y,20))
    assert mp.mpf(lo)<Y<mp.mpf(hi)
rng=np.random.default_rng(611)
T,W=leggauss(260)
errs=[]
for n in [3,5,9,11]:
    k=np.exp(rng.normal(size=(n,n))*.85)
    np.fill_diagonal(k,0)
    k=k/n
    L=k-np.diag(np.sum(k,axis=1))
    M=L.T.copy();M[-1,:]=1
    mu=np.linalg.solve(M,np.eye(n)[-1])
    b=np.arange(n)%2
    q=k*mu[:,None]
    c=(q+q.T)/2
    J=q-q.T
    sig=np.sum(J**2/(c+np.eye(n)),axis=1)/(2*mu)
    for rho in [.01,.045,.075]:
        def H(s,u):
            return 2*owens_t(ndtri(np.clip(u,0,1)),np.sqrt(s/(1-s)))
        end=mu@H(1-rho,expm(L)@b)
        val=0
        for t,w in zip((T+1)/2,W/2):
            t,w=t**3,w*3*t*t
            s=rho+t*(1-2*rho)
            a=np.sqrt(s/(1-s))
            u=expm(t*L)@b
            d=u[None,:]-u[:,None]
            z=ndtri(u)
            B=H(s,u)
            g=1-2*ndtr(a*z)
            R=B[:,None]+d*g[:,None]-B[None,:]
            Ht=(1-2*rho)*np.exp(-.5*(1+a*a)*z*z)/(2*np.pi*np.sqrt(s*(1-s)))
            val+=w*(mu@Ht+(q*R).sum())
            for edge in (np.abs(d)<.25,np.abs(d)>=.25):
                E=(c*edge*d*d).sum(axis=1)/(2*mu)
                A=(J*edge*d).sum(axis=1)/(2*mu)
                assert np.all(A*A<=sig*E+1e-13)
        errs.append(abs(end-val))
print('Owen T integral identities for 12 asymmetric examples within tolerance')
assert max(errs)<2e-8
