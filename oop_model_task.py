class CheaterModel:
    def __init__(self):
        self.limit = 0
    def fit(self, headshots):
        self.limit = sum(headshots)/len(headshots)
    def predict(self, new_headshots):
        result = []
        for h in new_headshots:
            if h > self.limit:
                result.append(1)
            else:
                result.append(0)
        return result
        

model = CheaterModel()
print("before fit:", model.limit)

model.fit([20,30,40,70,90])
print("after fit:", model.limit)


print("after predict:", model.predict([80,35,60]))

