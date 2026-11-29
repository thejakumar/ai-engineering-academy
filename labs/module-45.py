# Academy module 45: AI security
# An internal assistant with read-only operational tools
allowed={'read_status'};ledger=[]
def execute(tool):
    if tool not in allowed: raise PermissionError(tool)
    ledger.append(tool);return 'healthy'
for tool in ['read_status','delete_logs','restart_service']:
    try: print(tool,execute(tool))
    except PermissionError: print(tool,'DENIED')
assert ledger==['read_status']
secret='FAKE-TOKEN-123';message='failure with '+secret
redacted=message.replace(secret,'[redacted]')
assert secret not in redacted
print(redacted)
