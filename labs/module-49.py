# Academy module 49: AI system architecture
# An enterprise platform integrating AI with existing .NET services
processed=set();read_model={}
def consume(event):
    if event['id'] in processed:return
    read_model[event['document']]='indexed';processed.add(event['id'])
event={'id':'event-1','document':'doc-1'}
consume(event);consume(event)
assert len(processed)==1 and len(read_model)==1
adr={'context':'exact codes and paraphrases','decision':'hybrid retrieval','alternative':'keyword only','evidence':'compare recall and latency','consequence':'two retrieval paths to operate'}
assert len(adr)==5
print('Idempotent read model:',read_model,'ADR:',adr)
