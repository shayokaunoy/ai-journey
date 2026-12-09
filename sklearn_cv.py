import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier

data = pd.read_csv("players.csv")
X = data[["kills", "headshot"]]
y = data["real"]

for seed in range(1,6):
    X_train, X_test, y_train, y_test =train_test_split(X, y, test_size=0.3, random_state=seed)
    tree = DecisionTreeClassifier(max_depth=2, random_state=1)
    tree.fit(X_train, y_train)
    print(seed, round(tree.score(X_test, y_test),3))