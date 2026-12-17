class PriceModel:
    def __init__(self):
        self.rate = 0
    def fit(self, hours, prices):
        self.rate = sum(prices) / sum(hours)
    def predict(self, new_hours):
        result = []
        for h in new_hours:
            result.append(h * self.rate)
        return result

model = PriceModel()
print("before fit:", model.rate)

model.fit([10,20,30], [25,35,60])
print("after fit", model.rate)

print("predict:", model.predict([50,15]))