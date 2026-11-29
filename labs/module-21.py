# Academy module 21: Sequence modeling
# A restaurant forecasting daily meal demand
values=[10,12,9,15,13,14,16,15]
pairs=[(values[i-2:i],values[i]) for i in range(2,len(values))]
assert pairs[0]==([10,12],9)
train,test=pairs[:4],pairs[4:]
errors=[abs(target-window[-1]) for window,target in test]
print('Lag rows:',pairs,'Future-window baseline MAE:',sum(errors)/len(errors))
lengths=[2,4];mask=[[i<n for i in range(4)] for n in lengths]
assert sum(map(sum,mask))==6
print('Padding mask:',mask)
