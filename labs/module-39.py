# Academy module 39: Data pipelines at scale
# A retail event platform processing orders across stores
events=[{'id':'A','day':1,'amount':2},{'id':'B','day':2,'amount':3},{'id':'A','day':1,'amount':2}]
seen=set();daily={}
for e in events:
    if e['id'] in seen: continue
    seen.add(e['id']);daily[e['day']]=daily.get(e['day'],0)+e['amount']
assert sum(daily.values())==5
sink={}
for _ in range(2):
    for day,total in daily.items(): sink[day]=total
assert len(sink)==2 and sum(sink.values())==5
print('Deduplicated, idempotent daily totals:',sink)
