from sklearn.metrics import confusion_matrix, precision_score, recall_score

real    = [1, 1, 1, 1, 1, 0, 0, 0, 0, 0]
model_a = [1, 1, 1, 1, 1, 1, 1, 1, 0, 0]
model_b = [1, 1, 1, 0, 0, 0, 0, 0, 0, 0]

print("Model A")
print(confusion_matrix(real, model_a))
print("Precision:", precision_score(real, model_a))
print("Recall:", recall_score(real, model_a))


print("Model_B")
print(confusion_matrix(real, model_b))
print("Precision:", precision_score(real, model_b))
print("Recall:", recall_score(real, model_b))

