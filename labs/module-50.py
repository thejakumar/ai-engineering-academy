# Academy module 50: Optimization and research
# A team evaluating a new retrieval technique
import numpy as np
baseline=np.array([.61,.59,.60]);candidate=np.array([.66,.65,.64])
paired=candidate-baseline
assert np.isclose(paired.mean(),.05)
print('Paired lift:',paired,'Mean:',paired.mean(),'Sample SD:',paired.std(ddof=1))
conditions={'queries':'q1','corpus':'c1','hardware':'same','changed_component':'reranker'}
print('Controlled comparison:',conditions)
