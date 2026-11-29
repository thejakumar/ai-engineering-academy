# Academy module 41: LLMOps and observability
# A documentation assistant monitored after release
import numpy as np
requests=[{'latency':100,'in':1000,'out':200,'supported':True},{'latency':800,'in':500,'out':100,'supported':False}]
p95=float(np.percentile([r['latency'] for r in requests],95))
cost=sum(r['in']/1e6*2+r['out']/1e6*8 for r in requests)
quality=sum(r['supported'] for r in requests)/len(requests)
assert quality==.5
print('P95 ms:',p95,'Hypothetical cost:',cost,'Support rate:',quality)
print('Version set:',{'prompt':'p1','model':'m1','corpus':'c1'})
