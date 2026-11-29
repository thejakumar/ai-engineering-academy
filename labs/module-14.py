# Academy module 14: Recommenders and ranking
# A music service generating a useful top-five playlist
import math
items=[('space',.9,1),('comedy',.8,0),('adventure',.7,1),('drama',.6,0)]
ranked=sorted(items,key=lambda x:x[1],reverse=True)
relevance=[r for _,_,r in ranked]
rr=next((1/(i+1) for i,r in enumerate(relevance) if r),0)
dcg=sum(r/math.log2(i+2) for i,r in enumerate(relevance))
ideal=sum(r/math.log2(i+2) for i,r in enumerate(sorted(relevance,reverse=True)))
print('Top 3:',ranked[:3],'P@3:',sum(relevance[:3])/3,'MRR:',rr,'NDCG:',dcg/ideal)
assert 0<=dcg/ideal<=1
