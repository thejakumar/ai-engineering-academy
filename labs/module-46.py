# Academy module 46: Privacy and governance
# A document platform handling personal data with limited retention
source={'doc1':{'name':'Synthetic Person','stock':5}}
index={'doc1':'stock 5'};cache={'doc1':'summary'}
minimized={k:v for k,v in source['doc1'].items() if k in {'stock'}}
assert minimized=={'stock':5}
for store in [source,index,cache]: store.pop('doc1',None)
assert all('doc1' not in store for store in [source,index,cache])
print('Synthetic coordinated deletion verified.')
