# Academy module 35: MCP and integration
# A read-only inventory integration for an assistant
# Tool-dispatch simulator; not a network MCP server.
tools={'inventory':{'required':['item_id'],'side_effect':False}}
def call(name,args,principal):
    if name not in tools: raise ValueError('unknown tool')
    item=args.get('item_id')
    if type(item) is not int or item<=0: raise ValueError('item_id')
    if item not in principal['items']: raise PermissionError('out of scope')
    return {'item_id':item,'stock':5}
principal={'items':{3}}
assert call('inventory',{'item_id':3},principal)['stock']==5
for value in [-1,'3',True]:
    try: call('inventory',{'item_id':value},principal)
    except ValueError: continue
    raise AssertionError('invalid input accepted')
print('Discovered tools:',tools,'Valid result:',call('inventory',{'item_id':3},principal))
