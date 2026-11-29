# Academy module 15: Model interpretability
# A lending-free product demand model that analysts can inspect
from sklearn.datasets import make_regression
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.inspection import permutation_importance
X,y=make_regression(n_samples=200,n_features=4,n_informative=2,noise=5,random_state=42)
a,b,c,d=train_test_split(X,y,random_state=42)
m=RandomForestRegressor(n_estimators=30,random_state=42,n_jobs=1).fit(a,c)
r=permutation_importance(m,b,d,n_repeats=3,random_state=42,scoring='neg_mean_absolute_error',n_jobs=1)
print('Held-out MAE increase after shuffle:',r.importances_mean)
assert len(r.importances_mean)==4
