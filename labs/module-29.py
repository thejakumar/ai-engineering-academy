# Academy module 29: RAG architecture
# A documentation assistant answering with verifiable citations
docs=[{'id':'d1','tenant':'A','text':'Startup cache reduces repeated initialization.'},{'id':'d2','tenant':'B','text':'Private release details.'}]
def answer(question,tenant):
    context=[d for d in docs if d['tenant']==tenant and 'startup' in question.lower() and 'Startup' in d['text']]
    if not context: return {'answer':'Insufficient evidence','sources':[]}
    return {'answer':context[0]['text'],'sources':[context[0]['id']]}
assert answer('Startup?', 'A')['sources']==['d1']
assert not answer('Unknown stock?', 'A')['sources']
assert not answer('Startup?', 'B')['sources']
print(answer('Startup?', 'A'))
# Deterministic evidence composer: verifies contracts without a model.
