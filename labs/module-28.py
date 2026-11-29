# Academy module 28: Search and retrieval
# An engineering knowledge base finding exact codes and related concepts
from collections import defaultdict
lexical=['A','B','C'];dense=['C','A','D'];scores=defaultdict(float)
for ranking in [lexical,dense]:
    for rank,doc in enumerate(ranking,1): scores[doc]+=1/(60+rank)
fused=sorted(scores,key=lambda d:(-scores[d],d))
assert fused[0]=='A'
relevant={'A','D'};hits=set(fused[:3])
print('RRF:',[(d,scores[d]) for d in fused])
print('Recall@3:',len(hits&relevant)/len(relevant))
