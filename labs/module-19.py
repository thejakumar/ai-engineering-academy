# Academy module 19: Training deep networks
# A support-text model with unstable training
from copy import deepcopy
losses=[1.3,.9,.7,.8]
best_epoch=min(range(len(losses)),key=losses.__getitem__)+1
assert best_epoch==3
checkpoint=None;best=float('inf')
for epoch,value in enumerate(losses,1):
    state={'epoch':epoch,'weights':[epoch*.1]}
    if value<best: best=value;checkpoint=deepcopy(state)
assert checkpoint['epoch']==3
print('Validation-selected checkpoint:',checkpoint)
gradient=[3.,4.];norm=sum(x*x for x in gradient)**.5
clipped=[x*min(1,2/norm) for x in gradient]
print('Clipped norm:',sum(x*x for x in clipped)**.5)
