import joblib
import pandas as pd

model = joblib.load("cheat_model.joblib")

new_player = pd.DataFrame({"kills": [8], "headshot": [75]})
print("new player:", model.predict(new_player))

print("scaler mean:", model["scaler"].mean_)
print("model coef:", model["model"].coef_)