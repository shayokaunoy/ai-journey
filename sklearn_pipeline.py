import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.model_selection import cross_val_score

data = pd.read_csv("players.csv")

X = data[["kills", "headshot"]]
y = data["real"]

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)

pipe = Pipeline([
    ("scaler", StandardScaler()),
    ("model", LogisticRegression(random_state=42))
])

pipe.fit(X_train, y_train)
print("test score", round(pipe.score(X_test, y_test),3))

new_player = pd.DataFrame({"kills": [8], "headshot": [75]})
print("new player:", pipe.predict(new_player))
print("cheater chance:", pipe.predict_proba(new_player)[:,1].round(2))

pipe_scores = cross_val_score(pipe, X, y, cv =5)
print("5 scores:", pipe_scores.round(3))
print("mean:", pipe_scores.mean().round(3))


