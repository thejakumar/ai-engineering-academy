# Academy module 8: Supervised learning basics
# A delivery service predicting arrival times and late deliveries
import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error
X=np.arange(1,11).reshape(-1,1)
y=2*X[:,0]+1
model=LinearRegression().fit(X[:7],y[:7])
baseline=np.repeat(y[:7].mean(),3)
print('Prediction at 4:',model.predict([[4]])[0])
print('Test MAE:',mean_absolute_error(y[7:],model.predict(X[7:])))
print('Baseline MAE:',mean_absolute_error(y[7:],baseline))
assert np.isclose(model.predict([[4]])[0],9)
