# Academy module 27: Embeddings and vector search
# A technical-document search tool for a .NET team
import numpy as np
docs=np.array([[1.,0.,1.],[0.,1.,0.],[.8,.1,1.]])
query=np.array([1.,0.,1.]);tenants=np.array(['A','B','A'])
norms=np.linalg.norm(docs,axis=1)
scores=docs@query/(norms*np.linalg.norm(query))
allowed=np.flatnonzero(tenants=='A')
rank=allowed[np.argsort(-scores[allowed],kind='stable')]
assert all(tenants[rank]=='A')
print('Authorized exact ranking:',rank,'Scores:',scores[rank])
print('Raw FP32 bytes for 1M × 768:',1000000*768*4)
assert 1000000*768*4==3072000000
