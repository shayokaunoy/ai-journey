import pandas as pd
pd.set_option("display.max_columns", None)
from sklearn.tree import export_text

players = pd.DataFrame({
    "kills": [9, 2, 6, 4],
    "weapon": ["sniper", "rifel", "pistol", "sniper"],
    "map": ["desert", "city", "city", "forest"]

})

print("before")
print(players)

encoded = pd.get_dummies(players, columns=["weapon", "map"], dtype=int)

print("after:")
print(encoded)

from sklearn.tree import DecisionTreeClassifier

real = [1, 0, 0, 1]

tree = DecisionTreeClassifier(random_state=42)
tree.fit(encoded, real)
print("model says:", tree.predict(encoded))
print("real:      ", real)

new_player = pd.DataFrame({
    "kills": [7],
    "weapon": ["rifel"],
    "map": ["forest"]
})

new_encoded = pd.get_dummies(new_player, columns=["weapon", "map"], dtype=int)
new_encoded = new_encoded.reindex(columns=encoded.columns, fill_value=0)
print(new_encoded)
print("new player:", tree.predict(new_encoded))
print(export_text(tree, feature_names=list(encoded.columns)))


