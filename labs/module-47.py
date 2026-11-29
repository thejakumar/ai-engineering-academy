# Academy module 47: Responsible AI
# An accessible recommendation feature with human oversight
groups={'small':{'errors':3,'n':10},'large':{'errors':10,'n':100}}
for name,g in groups.items(): print(name,'error rate',g['errors']/g['n'],'count',g['n'])
assert groups['small']['errors']/groups['small']['n']==.3
review={'risk':'unsupported recommendation','owner':'reviewer','evidence':'source required','can_override':True}
assert review['can_override']
print('Review contract:',review)
# These fixture group names are not demographic fairness conclusions.
