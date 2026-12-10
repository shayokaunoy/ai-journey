import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression

data = pd.read_csv("players.csv")
X = data[["kills", "headshot"]]

print("before scaling")
print(X.describe().round(2))

scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

scaled_table = pd.DataFrame(X_scaled, columns=X.columns)
print("after scaling")
print(scaled_table.head().round(2))
print(scaled_table.describe().round(2))

y = data["real"]

X_train, X_test, y_train, y_test = train_test_split(X,y, test_size=0.3, random_state=42)

model = LogisticRegression( random_state=42)
model.fit(X_train, y_train)
print("logistic, normal X:", round(model.score(X_test, y_test), 3))

Xs_train, Xs_test, ys_train, ys_test = train_test_split(X_scaled, y, test_size=0.3, random_state=42)

model_s = LogisticRegression(random_state=42)
model_s.fit(Xs_train, ys_train)
print("logistic, scaled X:", round(model_s.score(Xs_test, ys_test), 3))