from sklearn.metrics import confusion_matrix, precision_score, recall_score, f1_score

real = [1, 0, 1, 1, 0, 0, 1, 0, 0, 1]
model= [1, 0, 0, 1, 1, 1, 1, 0, 0, 1]

print(confusion_matrix(real, model))
print("Precision:", precision_score(real, model))
print("Recall:", recall_score(real, model))
print("F1 Score:", f1_score(real, model))