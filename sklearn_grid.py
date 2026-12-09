import pandas as pd
from sklearn.tree import DecisionTreeClassifier
from sklearn.model_selection import GridSearchCV
from sklearn.ensemble import RandomForestClassifier
from sklearn.tree import export_text


data = pd.read_csv("players.csv")
X = data[["kills", "headshot"]]
y = data["real"]

tree = DecisionTreeClassifier(random_state=42)
settings = {"max_depth": range(1,11)}

grid = GridSearchCV(tree, settings, cv=5)
grid.fit(X, y)

print("best depth:", grid.best_params_)
print("best score:", round(grid.best_score_, 3))

forest = RandomForestClassifier(random_state=42)
settings2 = {"n_estimators": [50, 100], "max_depth": range(1,11)}

grid2 = GridSearchCV(forest, settings2, cv=5)
grid2.fit(X, y)

print("best depth:", grid2.best_params_)
print("best score:", round(grid2.best_score_, 3))

new_players = pd.DataFrame({
    "kills": [2, 5, 3, 8],
    "headshot": [40, 80, 70, 75]
})

print(grid.predict(new_players))
print(grid.predict_proba(new_players)[:,1].round(2))
print(X.describe())
print(export_text(grid.best_estimator_, feature_names=["kills", "headshot"]))
