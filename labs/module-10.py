# Academy module 10: Regression methods
# A used-car marketplace estimating prices and demand counts
import numpy as np
from sklearn.preprocessing import PolynomialFeatures,StandardScaler
from sklearn.linear_model import Ridge
from sklearn.pipeline import make_pipeline
from sklearn.metrics import mean_absolute_error,mean_squared_error
rng=np.random.default_rng(42)
X=np.linspace(-2,2,60).reshape(-1,1);y=3*X[:,0]+rng.normal(0,1,60)
for degree,alpha in [(1,0.01),(10,0.001),(10,10)]:
    m=make_pipeline(PolynomialFeatures(degree),StandardScaler(),Ridge(alpha=alpha))
    m.fit(X[::2],y[::2])
    print(degree,alpha,'train/test MAE',mean_absolute_error(y[::2],m.predict(X[::2])),mean_absolute_error(y[1::2],m.predict(X[1::2])))
assert np.isclose(mean_absolute_error([10,20,30],[12,18,29]),5/3)
print('Known RMSE:',np.sqrt(mean_squared_error([10,20,30],[12,18,29])))
