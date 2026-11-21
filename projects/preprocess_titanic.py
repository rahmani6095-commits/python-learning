import pandas as pd
import numpy as np
def prepare_data(df):
    df_cleaned=df.copy()
    df_cleaned=df_cleaned.drop(columns=["Name","Ticket","PassengerId","Cabin"])
    df_cleaned=df_cleaned.dropna(subset="Embarked")
    df_cleaned["Age"]=df_cleaned["Age"].fillna(df_cleaned["Age"].median())
    df_cleaned["FamilySize"]=df_cleaned["SibSp"]+df_cleaned["Parch"]+1
    df_cleaned=df_cleaned.drop(columns=["SibSp","Parch"])
    df_cleaned["IsAlone"]=np.where(df_cleaned["FamilySize"]==1,1,0)
    df_cleaned["Sex"]=df_cleaned["Sex"].map({"male":0,"female":1})
    df_cleaned["Embarked"]=df_cleaned["Embarked"].map({"C":0,"Q":1,"S":2})
    return df_cleaned
