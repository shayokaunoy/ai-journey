import pandas as pd

players = pd.DataFrame({
    "kills": [9, 2, 6, 4],
    "weapon": ["sniper", "rifel", "pistol", "sniper"]

})

print("before")
print(players)

encoded = pd.get_dummies(players, columns=["weapon"], dtype=int)

print("after:")
print(encoded)