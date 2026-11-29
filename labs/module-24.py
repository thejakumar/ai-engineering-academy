# Academy module 24: LLM foundations
# A local assistant producing structured product summaries
import numpy as np,json
logits=np.array([1.,2.,3.])
for temperature in [.5,1.,2.]:
    scaled=logits/temperature;exp=np.exp(scaled-scaled.max());p=exp/exp.sum()
    assert np.isclose(p.sum(),1)
    print('Temperature:',temperature,'Token distribution:',p)
def validate(x):
    if set(x)!={'summary','source_ids'}: raise ValueError('fields')
    if not isinstance(x['summary'],str) or not isinstance(x['source_ids'],list): raise ValueError('types')
    if not all(isinstance(s,str) for s in x['source_ids']): raise ValueError('source types')
    return x
print(validate(json.loads('{"summary":"Toy example","source_ids":["doc-1"]}')))
# Numerical token sampling and schema validation, not a real LLM call.
