# Academy module 42: Containers and cloud
# A containerized prediction API on cloud infrastructure
from math import ceil
demand,capacity=120,50
replicas=ceil(demand/capacity)
assert replicas==3
def ready(state): return state['alive'] and state['model_loaded']
assert not ready({'alive':True,'model_loaded':False})
cache={('tenant-A','model-v1','query'): 'A result'}
assert ('tenant-B','model-v1','query') not in cache
print('Ideal replica count:',replicas,'Readiness and cache boundary checked.')
