import pandas as pd
from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split, cross_val_score, GridSearchCV
from sklearn.metrics import confusion_matrix, precision_score, recall_score


cancer = load_breast_cancer(as_frame=True)
data = cancer.frame

print("shape:", data.shape)
print(list(data.columns))
print(data["target"].value_counts())

data["cancer"] = 1 - data["target"]
print(data["cancer"].value_counts())

X = data.drop(columns=["target","cancer"])
y = data["cancer"]

print("X:", X.shape)
print("y:", y.shape)

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
print("train:", X_train.shape)
print("test:", X_test.shape)

pipe = Pipeline([
    ("scaler", StandardScaler()),
    ("model", LogisticRegression(random_state=42))
])

tree = DecisionTreeClassifier(random_state=42)
forest = RandomForestClassifier(n_estimators=100, random_state=42)

pipe_score = cross_val_score(pipe, X_train, y_train, cv=5)
tree_score = cross_val_score(tree, X_train, y_train, cv=5)
forest_score = cross_val_score(forest, X_train, y_train, cv=5)

print("logistic:", pipe_score.round(3), pipe_score.mean().round(3))
print("tree:", tree_score.round(3), tree_score.mean().round(3))
print("forest:", forest_score.round(3), forest_score.mean().round(3))

pipe_recall = cross_val_score(pipe, X_train, y_train, cv=5, scoring="recall")
tree_recall = cross_val_score(tree, X_train, y_train, cv=5, scoring="recall")
forest_recall = cross_val_score(forest, X_train, y_train, cv=5, scoring="recall")

print("logistic recall:", pipe_recall.round(3), pipe_recall.mean().round(3))
print("tree recall:", tree_recall.round(3), tree_recall.mean().round(3))
print("forest recall:", forest_recall.round(3), forest_recall.mean().round(3))

settings = {"model__C": [0.01, 0.1, 1, 10, 100]}

grid = GridSearchCV(pipe, settings, cv=5, return_train_score=True)
grid.fit(X_train, y_train)

print("best:", grid.best_params_)
print("best score:", round(grid.best_score_, 3))
print("all score:", grid.cv_results_["mean_test_score"].round(3))
print("train scores:", grid.cv_results_["mean_train_score"].round(3))

best_model = grid.best_estimator_
test_pred = best_model.predict(X_test)

print("test score:", round(best_model.score(X_test, y_test),3))
print("test patients:", len(y_test))
print("real cancer in test:", y_test.sum())
print(confusion_matrix(y_test, test_pred))
print("precision:", round(precision_score(y_test, test_pred),3))
print("recall:", round(recall_score(y_test, test_pred),3))

chance = best_model.predict_proba(X_test)[:,1]
pred_03 = (chance >= 0.3).astype(int)

print("treshold 0.3")
print(confusion_matrix(y_test, pred_03))
print("precision:", round(precision_score(y_test, pred_03),3))
print("recall:", round(recall_score(y_test, pred_03),3))



