import numpy as np
from sklearn.linear_model import LogisticRegression
import pandas as pd
from sklearn.metrics import precision_score, recall_score

kills = np.array([[1], [2], [3], [4], [5], [6], [7], [8]])
cheater = np.array([0, 0, 0, 1, 0, 1, 1, 1])

model = LogisticRegression()
model.fit(kills, cheater)

proba = model.predict_proba(kills)
print(proba)

table = pd.DataFrame({
    "kills": [1, 2, 3, 4, 5, 6, 7, 8],
    "reals": cheater,
    "honest_chance": proba[:, 0].round(2),
    "cheater_chance": proba[:, 1].round(2)
})

print(table)

chance = proba[:, 1]
ban_07 = (chance >= 0.7).astype(int)
ban_03 = (chance >= 0.3).astype(int)
print("Ban list 7:", ban_07)
print("Ban list 3:", ban_03)
print("Precision:", precision_score(cheater, ban_07))
print("Recall:", recall_score(cheater, ban_07))
print("Ban list 3:", ban_03)
print("Precision:", precision_score(cheater, ban_03))
print("Recall:", recall_score(cheater, ban_03))