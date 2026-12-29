#%%
import numpy as np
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
x=np.array([[.2,.4,.3,.1]])    
model=SimpleNN()
x_tensor=torch.FloatTensor(x)
print(model(x_tensor))
#%%
import numpy as np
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
x=np.array([1,2,3,4])
x_tensor=torch.FloatTensor(x)
model=SimpleNN()
print(model(x_tensor))
# %%
import torch
import torch.nn as nn
torch.tensor
torch.FloatTensor
torch.LongTensor
torch.max
torch.sum
torch.matmul
torch.no_grad
torch.save
torch.load
nn.Module
nn.Linear(in,out)
nn.ReLU()
nn.Sigmoid()
nn.CrossEntropyLoss()
nn.Sequential()
#%%
import numpy as np
x=np.array([[1,.2,.56,3]])
y=np.array([2])
np.random.seed(42)
w1=np.random.randn(4,10)*.1
b1=np.zeros(10)
w2=np.random.randn(10,3)*.1
def relu(z):
   return np.maximum(0,z)
def softmax(z):
    exp=np.exp(z-np.max(z,axis=1,keepdims=True))
    return exp/exp.sum(axis=1,keepdims=True)
def forward(x):
    z1=x@w1+b1
    a1=relu(z1)
    z2=a1@w2+b2
    a2=softmax(z2)
    return a2
probs=forward(x)
print(f"probability={probs}")
print(f"predict={np.argmax(probs)}")

# %%
import torch 
import torch.nn as nn
import numpy as np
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
x=np.array([[1,4,8,10]])
x_tensor=torch.FloatTensor(x)
model=SimpleNN()
print(model(x_tensor))      

# %%
import numpy as np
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
x=np.array([[.2,.4,.3,.1]])    
model=SimpleNN()
x_tensor=torch.FloatTensor(x)
print(model(x_tensor))
