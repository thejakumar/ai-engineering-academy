# Academy module 9: Classification methods
# A shopping platform routing customer messages
from math import log2
from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier
from sklearn.metrics import balanced_accuracy_score
def entropy(p):
    return -sum(x*log2(x) for x in p if x)
assert entropy([0.5,0.5]) == 1
X,y=load_breast_cancer(return_X_y=True)
train,test=train_test_split(range(len(y)),test_size=0.25,stratify=y,random_state=42)
for model in [DecisionTreeClassifier(max_depth=3,random_state=42),RandomForestClassifier(n_estimators=40,random_state=42,n_jobs=1),GradientBoostingClassifier(n_estimators=30,random_state=42)]:
    model.fit(X[train],y[train])
    print(type(model).__name__, round(balanced_accuracy_score(y[test],model.predict(X[test])),4))
# This built-in benchmark is educational, not a clinical decision tool.
