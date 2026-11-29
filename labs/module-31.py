# Academy module 31: LLM fine-tuning
# A small team deciding whether to adapt a language model
import numpy as np,hashlib,json
full=100*100;low_rank=100*4+4*100
assert low_rank==800
rng=np.random.default_rng(42);A=rng.normal(size=(100,4));B=rng.normal(size=(4,100))
update=A@B
assert update.shape==(100,100)
examples=[{'input':'stock?','output':'5'},{'input':'stock?','output':'5'},{'input':'price?','output':'10'}]
unique={hashlib.sha256(json.dumps(e,sort_keys=True).encode()).hexdigest():e for e in examples}
assert len(unique)==2
print('Full/low-rank parameters:',full,low_rank,'Unique examples:',len(unique))
# This demonstrates update structure and data audit, not actual LLM fine-tuning.
