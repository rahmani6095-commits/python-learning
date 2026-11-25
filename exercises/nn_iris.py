import torch
import torch.nn as nn
import torch.optim as optim
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import accuracy_score
#=============================================
#PART1:data preparing (آماده سازی داده ها)
#=============================================
iris=load_iris()
x,y=iris.data,iris.target
x_train,x_test,y_train,y_test=train_test_split(x,y,test_size=.2,random_state=42)
#scaling
scaler=StandardScaler()
x_train_transform=scaler.fit_transform(x_train)
x_test_transform=scaler.transform(x_test)
#conver numpy data to tensor
x_train_tensor=torch.FloatTensor(x_train_transform)
x_test_tensor=torch.FloatTensor(x_test_transform)
y_train_tensor=torch.LongTensor(y_train)
y_test_tensor=torch.LongTensor(y_test)
#===============================================
#PART2:model designing (طراحی ساختار کارخانه)
#===============================================
class SimpleNN(nn.Module):
    def __init__(self):
        super(SimpleNN,self).__init__()
        #layer1,input#4,hiden neuron#10
        self.fc1=nn.Linear(4,10)
        #next layer,input(from previous layer)#10,output(number of target classification)#3
        self.fc2=nn.Linear(10,3)
        #Activation Function (ReLU)
        self.relu=nn.ReLU()
    def forward(self,x):
        #data stream consecutively
        x=self.fc1(x)
        x=self.relu(x)
        x=self.fc2(x)
        return(x)
#==================================================================    
#PART3:provide model learning tools (تجهیز کارخانه برای یادگیری)
#==================================================================
model=SimpleNN()
#Loss Function (CrossEntropy) for classification#3
criterion=nn.CrossEntropyLoss()
#optimizer Adam,learning rate#0.01
optimizer=optim.Adam(model.parameters(),lr=0.01)
#=============================================
#PART4:learning loop (حلقه آموزش)
#=============================================
epochs=100
for epoch in range(epochs):
    #reset previous gradients
    optimizer.zero_grad()
    #prediction with exist weights
    outputs=model(x_train_tensor)
    #loss calculating
    loss=criterion(outputs,y_train_tensor)
    #finding new gradient
    loss.backward()
    #weights correction
    optimizer.step()
#=============================================    
#PART5:model test (امتحان گرفتن از کارخانه)
#=============================================
model.eval() #test mode
with torch.no_grad():#saying model no need to learn anymore
    test_outputs=model(x_test_tensor)
    _, predicted=torch.max(test_outputs.data,1)
#accuracy calculate
accuracy=accuracy_score(y_test_tensor,predicted)
print(f"Accuracy for Neural Network is: {accuracy*100:.2f}%")                