import joblib
from sklearn.datasets import load_breast_cancer

model = joblib.load("cancer_model.joblib")

data = load_breast_cancer(as_frame=True).frame
new_patients = data.drop(columns=["target"]).tail(5)

chance = model.predict_proba(new_patients)[:,1]
result = (chance >= 0.4).astype(int)

print("chance:", chance.round(3))
print("cancer (1) or not (0):", result)

real = 1 - data["target"].tail(5)
print("real:                   ",real.values)