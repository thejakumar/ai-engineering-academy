# Academy module 40: MLOps fundamentals
# A team promoting models through controlled releases
import hashlib,json
config={'seed':42,'depth':4,'data':'snapshot-1'}
identity=hashlib.sha256(json.dumps(config,sort_keys=True).encode()).hexdigest()
runs=[{'id':'good','score':.9},{'id':'bad','score':.6}]
registry={r['id']:'validated' if r['score']>=.85 else 'rejected' for r in runs}
assert registry=={'good':'validated','bad':'rejected'}
print('Run configuration hash:',identity,'Gates:',registry)
