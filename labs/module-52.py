# Academy module 52: Edge and emerging AI
# A private document classifier running on a laptop
import time,statistics,numpy as np
X=np.arange(64,dtype=np.float32);W=np.ones(64,dtype=np.float32)
reference=float(X@W);timings=[]
for _ in range(100):
    start=time.perf_counter_ns();value=float(X@W);timings.append((time.perf_counter_ns()-start)/1e6)
assert value==reference
print('Toy CPU kernel P50/P95 milliseconds:',statistics.median(timings),np.percentile(timings,95))
print('Raw weight bytes:',W.nbytes,'Quality parity:',value==reference)
print('Not a full application benchmark or ONNX export.')
