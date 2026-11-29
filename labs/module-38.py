# Academy module 38: Multimodal AI
# An accessible assistant combining product images and spoken questions
# Synthetic extraction records; no vision or speech model runs here.
records=[{'modality':'OCR','value':50,'source':'image-1'},{'modality':'speech','value':15,'source':'audio-1','start':0,'end':1}]
values={r['value'] for r in records}
result={'status':'needs verification' if len(values)>1 else 'consistent','evidence':records}
assert result['status']=='needs verification'
chunks=[(0,'check'),(1,'the'),(2,'receipt')]
assert [i for i,_ in chunks]==list(range(len(chunks)))
print(result,'Transcript:',' '.join(t for _,t in chunks))
