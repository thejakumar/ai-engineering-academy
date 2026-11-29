# Academy module 4: Linear algebra
# A movie search tool comparing numerical representations
import numpy as np
def cosine(a,b):
    a,b=np.asarray(a,dtype=float),np.asarray(b,dtype=float)
    if a.shape != b.shape: raise ValueError('shape mismatch')
    den=np.linalg.norm(a)*np.linalg.norm(b)
    if den == 0: raise ValueError('zero vector')
    return float(a@b/den)
a,b=np.array([1,2,3]),np.array([2,4,6])
assert np.isclose(cosine(a,b),1)
print('Dot:', a@b, 'Cosine:', cosine(a,b))
print('Distances:', np.linalg.norm(np.array([1,2])-np.array([5,5])), np.abs(np.array([1,2])-np.array([5,5])).sum())
