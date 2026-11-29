# Academy module 44: AI reliability engineering
# A customer-facing assistant with an availability objective
eligible=10000;slo=.99
budget=eligible*(1-slo)
assert round(budget)==100
failures=0;opened=False;calls=0
for _ in range(10):
    if opened: continue
    calls+=1;failures+=1
    if failures>=3: opened=True
assert calls==3
print('Failure budget:',round(budget),'Dependency calls before circuit opened:',calls)
