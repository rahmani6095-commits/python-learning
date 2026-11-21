import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.metrics import roc_curve,auc
import matplotlib.pyplot as plt
import joblib
from preprocess_titanic import prepare_data
new_data=pd.read_csv("https://raw.githubusercontent.com/datasciencedojo/datasets/master/titanic.csv")
x1=prepare_data(new_data)
x=x1.drop(columns="Survived")
y=x1["Survived"]
x_train,x_test,y_train,y_test=train_test_split(x,y,test_size=.2,random_state=42)
model=joblib.load("titanic1_model.pkl")
y_probas=model.predict_proba(x_test)[:,1]
fpr,tpr,thresholds=roc_curve(y_test,y_probas)
roc_auc=auc(fpr,tpr)
print(f"AUC= {roc_auc:.3f}")