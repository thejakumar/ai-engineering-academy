import numpy as np
from collections import Counter
from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
class SimpleKNN:
    def __init__(self,k=5): self.k=k
    def fit(self,X,y):
        self.X_train=np.asarray(X,dtype=float);self.y_train=np.asarray(y)
        if self.X_train.ndim!=2 or len(self.X_train)!=len(self.y_train): raise ValueError('Invalid training shapes')
        if not 1<=self.k<=len(X): raise ValueError('Invalid K')
        return self
    def predict_one(self,x):
        x=np.asarray(x,dtype=float)
        if x.shape!=self.X_train.shape[1:]: raise ValueError('Invalid feature shape')
        distances=np.linalg.norm(self.X_train-x,axis=1)
        indices=np.argsort(distances,kind='stable')[:self.k]
        counts=Counter(self.y_train[indices])
        # Deterministic ties: highest vote count, then smallest label.
        return min(counts,key=lambda label:(-counts[label],label))
    def predict(self,X): return np.array([self.predict_one(x) for x in X])
digits=load_digits()
X_train,X_test,y_train,y_test=train_test_split(digits.data,digits.target,test_size=.2,random_state=42,stratify=digits.target)
model=SimpleKNN(k=5).fit(X_train,y_train)
accuracy=accuracy_score(y_test,model.predict(X_test))
print('Training/test shapes:',X_train.shape,X_test.shape)
print('Digit test accuracy:',round(accuracy,4))
assert X_train.shape[1]==64 and accuracy>.9
# Keep K=5 fixed here. Tune K using training-fold cross-validation, never this final test set.
