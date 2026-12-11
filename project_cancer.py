import pandas as pd
from sklearn.datasets import load_breast_cancer

cancer = load_breast_cancer(as_frame=True)
data = cancer.frame

print("shape:", data.shape)
print(list(data.columns))
print(data["target"].value_counts())

data["cancer"] = 1 - data["target"]
print(data["cancer"].value_counts())

X = data.drop(columns=["target","cancer"])
y = data["cancer"]

print("X:", X.shape)
print("y:", y.shape)