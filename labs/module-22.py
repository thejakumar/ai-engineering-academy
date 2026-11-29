# Academy module 22: Attention and transformers
# A small document model combining information across tokens
import numpy as np
X=np.array([[1.,0.],[0.,1.],[1.,1.]])
Q,K,V=X,X,X
scores=Q@K.T/np.sqrt(Q.shape[1])
scores[np.triu_indices(len(X),1)]=-np.inf
stable=scores-np.max(scores,axis=1,keepdims=True)
weights=np.exp(stable);weights/=weights.sum(axis=1,keepdims=True)
assert np.allclose(weights.sum(1),1)
assert weights[0,1]==0
print('Causal attention weights:',weights,'Output:',weights@V)
