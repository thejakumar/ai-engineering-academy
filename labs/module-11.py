# Academy module 11: Feature engineering
# A marketplace training a model on product, price and date fields
import numpy as np
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder,StandardScaler
from sklearn.impute import SimpleImputer
from sklearn.pipeline import make_pipeline
from sklearn.linear_model import LogisticRegression
X=np.array([[10,'tea'],[20,'coffee'],[None,'tea'],[40,'coffee'],[50,'tea'],[60,'coffee']],dtype=object)
y=[0,0,0,1,1,1]
pre=ColumnTransformer([('num',make_pipeline(SimpleImputer(),StandardScaler()),[0]),('cat',OneHotEncoder(handle_unknown='ignore'),[1])])
m=make_pipeline(pre,LogisticRegression()).fit(X,y)
new=np.array([[None,'juice'],[35,'tea']],dtype=object)
out=m.predict_proba(new)
assert out.shape==(2,2) and np.allclose(out.sum(axis=1),1)
print('Unknown category and missing value:',out)
