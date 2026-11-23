from sklearn.datasets import load_iris
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import GridSearchCV
iris=load_iris()
x,y=iris.data,iris.target
model=RandomForestClassifier(random_state=42)
param_grid={"n_estimators":[10,50,100],"max_depth":[3,5,None]}
grid_search=GridSearchCV(estimator=model,param_grid=param_grid,cv=5)
grid_search.fit(x,y)
print("best parameters",grid_search.best_params_)
print("best Accuracy",grid_search.best_score_)