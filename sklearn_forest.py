import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split

table = pd.read_csv("players.csv")

X = table[["kills", "headshot"]]
y = table["real"]

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)

forest = RandomForestClassifier(n_estimators=100, random_state=42)
forest.fit(X_train, y_train)

print("forest Train:", round(forest.score(X_train, y_train),3))
print("forest Test:", round(forest.score(X_test, y_test),3))

result = X_test.copy()
result["real"] = y_test
result["model"] = forest.predict(X_test)
result["chance"] = forest.predict_proba(X_test)[:,1]
print(result.head(10))
importance = pd.Series(forest.feature_importances_, index=X_train.columns)
print(importance)