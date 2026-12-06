import numpy as np
from sklearn.metrics import precision_score, recall_score

real = np.array([1, 1, 0, 1, 0, 0])
probability = np.array([0.95, 0.80, 0.60, 0.45, 0.30, 0.10])

model_03 = (probability >= 0.70).astype(int)

print("mdoel 0.3:", model_03)
print("Precision 0.3:", precision_score(real, model_03))
print("recall 0.3", recall_score(real, model_03))