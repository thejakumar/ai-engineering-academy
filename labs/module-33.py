# Academy module 33: Agent fundamentals
# A support agent allowed to inspect logs but not change production
ledger=[]
def dispatch(name,payload):
    if name!='read_logs': raise PermissionError('tool denied')
    if type(payload.get('service_id')) is not int or payload['service_id']<1: raise ValueError('service_id')
    ledger.append(name);return {'status':'degraded','service_id':payload['service_id']}
state={'steps':0,'observations':[]}
while state['steps']<3:
    state['steps']+=1;state['observations'].append(dispatch('read_logs',{'service_id':1}));break
try: dispatch('delete_logs',{})
except PermissionError: pass
assert ledger==['read_logs']
print(state,'Ledger:',ledger)
