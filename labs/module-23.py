# Academy module 23: NLP foundations
# A support system routing product questions from text
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
texts=['screen broken','display cracked','battery fails','charger broken','refund request','return item','money back','cancel purchase']
labels=['hardware']*4+['orders']*4
m=make_pipeline(TfidfVectorizer(),LogisticRegression()).fit(texts,labels)
queries=['broken screen','return purchase','not broken']
print(list(zip(queries,m.predict(queries))))
v=m[0];print('Vocabulary:',v.get_feature_names_out())
assert 'not' not in v.vocabulary_
print('The unseen negation demonstrates a vocabulary and evaluation limitation.')
