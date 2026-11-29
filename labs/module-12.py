# Academy module 12: ML evaluation
# A security operations team balancing missed incidents and alert volume
import numpy as np
from sklearn.metrics import precision_score,recall_score,brier_score_loss
y=np.array([1,0,1,1,0]);scores=np.array([.9,.7,.4,.8,.2])
for t in [.3,.5,.7]:
    pred=scores>=t
    fp=np.sum((pred==1)&(y==0));fn=np.sum((pred==0)&(y==1))
    print(t,'precision',precision_score(y,pred),'recall',recall_score(y,pred),'cost',fp+5*fn)
assert np.isclose(brier_score_loss([1,0],[.8,.2]),.04)
