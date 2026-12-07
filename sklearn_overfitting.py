import pandas as pd
from sklearn.tree import DecisionTreeClassifier
from sklearn.model_selection import train_test_split

table = pd.read_csv("players.csv")

X = table[["kills", "headshot"]]
y = table["real"]

X_train, X_test, y_train, y_test = train_test_split(X,y, test_size=0.3, random_state=42)

small_tree = DecisionTreeClassifier(max_depth=2, random_state=42)
small_tree.fit(X_train, y_train)

big_tree = DecisionTreeClassifier(random_state=42)
big_tree.fit(X_train, y_train)

print("small tree train:", small_tree.score(X_train, y_train))
print("small tree test:", small_tree.score(X_test, y_test))
print("big tree train:", big_tree.score(X_train, y_train))
print("big tree test:", big_tree.score(X_test, y_test))



for depth in range(1,11):
    tree = DecisionTreeClassifier(max_depth=depth,random_state=42)
    tree.fit(X_train, y_train)
    print("depth:", depth, "train:", round(tree.score(X_train, y_train),3), "test:", round(tree.score(X_test, y_test),3))
          
