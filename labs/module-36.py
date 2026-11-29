# Academy module 36: Agent memory and planning
# An assistant remembering project decisions with explicit retention
records=[{'id':1,'text':'Use hybrid search','expires':20,'verified':True},{'id':2,'text':'Old guess','expires':5,'verified':False}]
def retrieve(now): return [r for r in records if r['expires']>now and r['verified']]
assert [r['id'] for r in retrieve(10)]==[1]
records[:]=[r for r in records if r['id']!=1]
assert retrieve(10)==[]
plan=[{'step':'collect','status':'pending'},{'step':'verify','status':'pending'}]
print('After deletion:',retrieve(10),'Plan remains:',plan)
