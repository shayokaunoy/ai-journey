import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error
from sklearn.model_selection import train_test_split

X = np.array([[60, 2020], [80, 2027], [30, 2014], [20, 2025], [50, 2026],
              [40, 2018], [70, 2023], [10, 2027], [90, 2016], [35, 2024]])
y = np.array([30, 60, 15, 45, 50, 25, 40, 55, 20, 45])

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.4, random_state=50)

print(X_test)
print(y_test)

model = LinearRegression()
model.fit(X_train, y_train)

print(model.score(X_train, y_train))
print(model.score(X_test, y_test))

print(model.predict([[100, 2028]]))
print(y_test)

print(model.predict(X_test))
print(y_test - model.predict(X_test))
print(mean_absolute_error(y_train, model.predict(X_train)))

model2 = LinearRegression()
model2.fit(X_train[:, [0]], y_train)

print(mean_absolute_error(y_test, model2.predict(X_test[:,[0]])))