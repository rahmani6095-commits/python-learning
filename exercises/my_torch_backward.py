#%%
import torch 
import torch.nn as nn
class SimpleNN(nn.Module):
    def __init__(self):
        super().__init__()
        self.fc1=nn.Linear(4,10)
        self.fc2=nn.Linear(10,3)
        self.relu=nn.ReLU()
    def forward(self,x):
        x=self.fc1(x)
        x=self.relu(x)
        x=self.fc2(x)
        return x
x=torch.randn(1,4)
y=torch.tensor([2])
model=SimpleNN()
z=model(x)
print(f"model output={z}")
criterion=nn.CrossEntropyLoss()
loss=criterion(z,y)
print(f"loss={loss}")
loss.backward()
print(f"weight grad for layer1={model.fc1.weight.grad}")
print(f"bias grad for layer1={model.fc1.bias.grad}")
print(f"weight grad for layer2={model.fc2.weight.grad}")
print(f"bias grad for layer2={model.fc2.bias.grad}")

# %%
import torch
import torch.nn as nn
model=nn.Linear(4,3)
x=torch.randn(1,4)
y=torch.tensor([2])
z=model(x)
print(f"model output={z}")
criterion=nn.CrossEntropyLoss()
loss=criterion(z,y)
print(f"loss={loss}")
loss.backward()
print(f"weigh grad={model.weight.grad}")
print(f"bias grad={model.bias.grad}")

# %%
import torch
import torch.nn as nn
model=nn.Linear(2,1)
x=torch.tensor([[1.0,2.0]])
y=torch.tensor([5.0])
output=model(x)
print(f"output={output.item()}")
loss=nn.MSELoss()(output,y)
print(f"loss={loss.item()}")
loss.backward()
print(f"weight grad={model.weight.grad}")
print(f"bias grad={model.bias.grad}")

