# ===== 1. setup lines =====
import pandas as pd
from sklearn.linear_model import LinearRegression, LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, accuracy_score

# ===== 2. data =====
games = pd.DataFrame({
    "hours": [10, 20, 30, 40, 50, 60, 70, 80],
    "rating": [3, 4, 5, 6 ,7 ,8, 9, 9],
    "price": [15, 20, 28, 33, 40, 46, 52, 60],
    "hit": [0, 0, 0, 1, 0, 1, 1, 1]
})

# ===== 3. regression: guess a NUMBER (price) =====

X = games[["hours"]]      # [[  ]] = X is a table
y = games["price"]        # [  ]  = y is one column
# two features X = games[["hours", "rating"]]

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=42)

model = LinearRegression()
model.fit(X_train, y_train)         # learn only from the train part

print("Coef:", model.coef_)
print("Intercept:", model.intercept_)
print("Train Score:", model.score(X_train, y_train))
print("Test Score", model.score(X_test, y_test))
print("MAE:", mean_absolute_error(y_test, model.predict(X_test)))

new_game = pd.DataFrame({"hours": [45]})         #my own new number needs a Dataframe
print("Price guess for 45 hours", model.predict(new_game))

# ===== 4. classification: guess YES/NO (hit) =====

X2 = games[["rating"]]
y2 = games["hit"]

X2_train, X2_test, y2_train, y2_test = train_test_split(X2, y2, test_size=0.25, random_state=42)

model2 = LogisticRegression()
model2.fit(X2_train, y2_train)

prediction = model2.predict(X2_test)
print("Real answer:", y2_test.tolist())
print("Model says:", prediction)
print("Accuracy:", accuracy_score(y2_test, prediction))

new_ratings = pd.DataFrame({"rating": [4, 8]})
print("Hit guess for rating 4 and 9", model2.predict(new_ratings))
print("Chance for rating 4 and 8:", model2.predict_proba(new_ratings))

many = pd.DataFrame({"rating": [2, 3, 4, 5, 6, 7, 8, 9]})
chances = model2.predict_proba(many)
print(chances)
many["hit_chance"] = chances[:,1]
print(many)