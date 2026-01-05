import pandas as pd
from sklearn.ensemble import IsolationForest
import joblib

df = pd.read_csv("data/plant_data.csv")
X = df[["temp", "pressure", "vibration"]]

model = IsolationForest(contamination=0.05, random_state=42)
model.fit(X)

joblib.dump(model, "models/model_iforest.pkl")
print("Saved models/model_iforest.pkl")
