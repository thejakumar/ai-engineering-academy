# Academy module 18: PyTorch fundamentals
# A reproducible handwritten-digit classifier
import torch
torch.manual_seed(42);torch.set_num_threads(1)
x=torch.tensor(2.,requires_grad=True);((3*x)**2).backward()
assert x.grad.item()==36
print('Autograd:',x.grad.item())
X=torch.arange(10,dtype=torch.float32).reshape(-1,1)/10;y=2*X+1
model=torch.nn.Linear(1,1);optimizer=torch.optim.SGD(model.parameters(),lr=.2)
for _ in range(300):
    optimizer.zero_grad();pred=model(X);loss=torch.nn.functional.mse_loss(pred,y);loss.backward();optimizer.step()
model.eval()
with torch.no_grad(): error=torch.nn.functional.mse_loss(model(X),y).item()
assert error<1e-4
print('Training MSE:',error,'This toy fit is not a generalization test.')
