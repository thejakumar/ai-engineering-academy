# Academy module 13: Unsupervised learning
# An online store exploring customer behavior without target labels
import numpy as np
from sklearn.datasets import make_moons
from sklearn.cluster import KMeans,DBSCAN
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import adjusted_rand_score,silhouette_score
X,truth=make_moons(n_samples=300,noise=.05,random_state=42)
X=StandardScaler().fit_transform(X)
for model in [KMeans(n_clusters=2,n_init=10,random_state=42),DBSCAN(eps=.3,min_samples=5)]:
    labels=model.fit_predict(X);mask=labels!=-1
    groups=len(set(labels[mask]))
    sil=silhouette_score(X[mask],labels[mask]) if 1<groups<mask.sum() else None
    print(type(model).__name__,'groups',groups,'noise',sum(~mask),'silhouette',sil,'ARI',adjusted_rand_score(truth,labels))
print('Known centroid means:',np.mean([1,2]),np.mean([9,10]))
