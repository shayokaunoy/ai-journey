import pandas as pd
import joblib
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline

data = pd.read_csv("players.csv")
X = data[["kills", "headshot"]]
y = data["real"]

X_train, X_test, y_train, y_test = train_test_split(X,y, test_size=0.3, random_state=42)

pipe = Pipeline([
    ("scaler", StandardScaler()),
    ("model", LogisticRegression(random_state=42))
])
pipe.fit(X_train, y_train)
print("test score:", round(pipe.score(X_test, y_test),3))

joblib.dump(pipe, "cheat_model.joblib")
print("saved")

