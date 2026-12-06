import numpy as np
from sklearn.linear_model import LogisticRegression

kills = np.array([[1], [2], [3], [4], [5], [6], [7], [9]])
cheater = np.array([0, 0, 0, 1, 0, 1, 1, 1])

model = LogisticRegression()
model.fit(kills, cheater)

proba = model.predict_proba(kills)
print(proba)