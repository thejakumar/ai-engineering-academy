# Academy module 17: Neural network foundations
# A game learning a small nonlinear movement predictor
import numpy as np
def loss(w): return (3*w)**2
x=2.;h=1e-5
numerical=(loss(x+h)-loss(x-h))/(2*h)
analytic=18*x
assert np.isclose(numerical,analytic)
print('Gradient check:',numerical,analytic)
rng=np.random.default_rng(42)
X=np.array([[0,0],[0,1],[1,0],[1,1]],dtype=float);y=np.array([[0],[1],[1],[0]])
W=rng.normal(size=(2,8));V=rng.normal(size=(8,1));b=np.zeros((1,8));c=np.zeros((1,1))
for _ in range(3000):
    H=np.tanh(X@W+b);P=1/(1+np.exp(-(H@V+c)))
    dz=(P-y)/len(X);dh=(dz@V.T)*(1-H*H)
    V-=.3*H.T@dz;c-=.3*dz.sum(0);W-=.3*X.T@dh;b-=.3*dh.sum(0)
assert np.array_equal(P>.5,y.astype(bool))
print('XOR predictions:',P.ravel())
