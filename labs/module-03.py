# Academy module 3: Numerical Python
# An online shop analyzing order lines and stock levels
import numpy as np
X = np.array([[1,2,3],[4,5,6],[7,8,9],[10,11,12]], dtype=float)
means = X.mean(axis=0)
centered = X - means
W = np.array([[1,0],[0,1],[1,1]], dtype=float)
assert np.allclose(centered.mean(axis=0), 0)
assert (X @ W).shape == (4,2)
selected = X[X[:,0] > 4].copy()
selected[0,0] = -1
assert X[2,0] == 7
print('Column means:', means, 'Projection:', X @ W)
