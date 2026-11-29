# Academy module 34: Agent orchestration
# An incident workflow that can resume after interruption
transitions={'collect':'diagnose','diagnose':'report','report':'done'}
checkpoint={'step':'collect','ledger':[]}
def resume(state):
    while state['step']!='done':
        action=state['step']
        if action not in state['ledger']: state['ledger'].append(action)
        state['step']=transitions[action]
    return state
resume(checkpoint);resume(checkpoint)
assert checkpoint['ledger']==['collect','diagnose','report']
print('Replay-safe local workflow:',checkpoint)
