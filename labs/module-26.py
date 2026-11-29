# Academy module 26: LLM APIs and application design
# An ASP.NET application calling an AI service reliably
attempts=0
def fake_transport():
    global attempts
    attempts+=1
    if attempts<3: raise TimeoutError('transient fixture')
    return {'result':'ok','request_id':'logical-1'}
def bounded_call(fn,limit=3):
    for i in range(limit):
        try: return fn()
        except TimeoutError:
            if i+1==limit: raise
            print('Retry delay in real client:',.1*2**i,'seconds plus jitter')
result=bounded_call(fake_transport)
assert attempts==3
print(result,'Attempts:',attempts)
print('Hypothetical cost:',1000/1e6*2+500/1e6*8)
