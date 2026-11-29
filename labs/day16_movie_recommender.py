import numpy as np
movies = ['Interstellar','The Martian','Arrival','Inception','Home Alone','Avengers','Gravity','Titanic','The Dark Knight','The Hangover']
# Manually assigned illustrative features: Sci-fi, Action, Emotion, Comedy, Space.
vectors = np.array([[10,5,9,1,10],[9,4,7,4,10],[10,2,9,1,3],[9,9,6,1,0],[0,3,5,10,0],[8,10,5,4,5],[8,6,8,0,10],[0,3,10,1,0],[2,10,7,0,0],[0,2,3,10,0]],dtype=float)
def cosine_similarity(a,b):
    a,b=np.asarray(a,dtype=float),np.asarray(b,dtype=float)
    if a.shape != b.shape: raise ValueError('Vector dimensions must match')
    denominator=np.linalg.norm(a)*np.linalg.norm(b)
    if denominator == 0: raise ValueError('Zero vectors are invalid')
    return float(np.dot(a,b)/denominator)
def recommend(query_index=0,k=3):
    scores=[(name,cosine_similarity(vectors[query_index],v)) for i,(name,v) in enumerate(zip(movies,vectors)) if i!=query_index]
    return sorted(scores,key=lambda pair:(-pair[1],pair[0]))[:k]
for name,score in recommend(): print(f'{name:20} Similarity: {score:.4f}')
assert recommend()[0][0]=='Gravity'
assert np.isclose(cosine_similarity([1,2,3],[10,20,30]),1)
try: cosine_similarity([0,0],[1,2])
except ValueError: pass
else: raise AssertionError('Zero vector accepted')
