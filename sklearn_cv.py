import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.model_selection import cross_val_score

data = pd.read_csv("players.csv")
X = data[["kills", "headshot"]]
y = data["real"]

for seed in range(1,6):
    X_train, X_test, y_train, y_test =train_test_split(X, y, test_size=0.3, random_state=seed)
    tree = DecisionTreeClassifier(max_depth=2, random_state=1)
    tree.fit(X_train, y_train)
    print(seed, round(tree.score(X_test, y_test),3))

big_tree = DecisionTreeClassifier(random_state=42)
big_scores = cross_val_score(big_tree, X, y, cv=5)
print("big tree scores:", big_scores.round(3))
print("big tree average:", big_scores.mean().round(3))

for depth in range(1,11):
   tree2 = DecisionTreeClassifier(max_depth=depth, random_state=42)
   score2 = cross_val_score(tree2, X, y, cv=5)
   print(depth, score2.mean().round(3))