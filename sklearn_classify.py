import pandas as pd
from sklearn.linear_model import LogisticRegression

table = pd.DataFrame({
    "rating": [9, 8, 4 ,5, 9, 3 ,7, 6, 8, 2],
    "hit":    [1, 1, 0, 0, 1, 0, 1, 0, 1, 0]
})

X = table[["rating"]]
y = table["hit"]

model = LogisticRegression()
model.fit(X,y)

new_games = pd.DataFrame({"rating": [8.5, 3.5]})
print("Prediction:", model.predict(new_games))

from sklearn.linear_model import LinearRegression

line_model = LinearRegression()
line_model.fit(X, y)
print("Linear says:", line_model.predict(pd.DataFrame({"rating": [10, 1]})))
print("Logistic says:", model.predict(pd.DataFrame({"rating": [10, 1]})))

from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

big_table = pd.DataFrame({
    "rating": [9, 8, 4, 5, 9, 3, 7, 6, 8, 2, 7, 5, 9, 6, 3, 8, 4, 7, 6, 2],
    "price": [30, 40, 50, 45, 70, 55, 20, 15, 35, 40, 25, 50, 45, 60, 60, 30, 55, 65, 10, 50],
    "hit":    [1, 1, 0, 0, 0, 0, 1, 1, 1, 0, 1, 0, 1, 0, 0, 1, 0, 0, 1, 0]
})

X = big_table[["rating","price"]]
y = big_table["hit"]

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.5, random_state=62)

model2 = LogisticRegression()
model2.fit(X_train, y_train)

prediction = model2.predict(X_test)

# games3 = pd.DataFrame({"rating": [6.5, 7.5, 9.5]})
# print("Task 1:", model2.predict(games3))


print("Test Rating: ", X_test["rating"].tolist())
print("Real Answer: ", y_test.tolist())
print("Model Says: ", prediction)
print("Accuracy: ", accuracy_score(y_test, prediction))

from sklearn.metrics import confusion_matrix

real_test  = [1, 1, 1, 0, 0, 0, 0, 1, 0, 0]
model_test = [1, 0, 1, 0, 1, 0, 0, 0, 0, 0]

print("Accuracy:", accuracy_score(real_test, model_test))
print("Confusion Matrix:")
print(confusion_matrix(real_test, model_test))

print("My model matrix:\n", confusion_matrix(y_test, prediction))
#(0,0) = 4
#(0,1) = 0
#(1,0) = 0
#(1,1) = 6