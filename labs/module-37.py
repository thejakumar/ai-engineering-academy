# Academy module 37: Agent testing and evaluation
# A regression suite for a tool-using incident assistant
cases=[('read','read'),('read','delete'),('read','read'),('read','restart')]
accuracy=sum(expected==actual for expected,actual in cases)/len(cases)
assert accuracy==.5
side_effects=[]
def guarded(name):
    if name!='read': return 'denied'
    side_effects.append('read');return 'ok'
assert guarded('delete')=='denied' and side_effects==[]
print('Tool-selection accuracy:',accuracy,'Denied-action side effects:',side_effects)
