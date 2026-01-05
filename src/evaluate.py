import pandas as pd
import joblib
from sklearn.metrics import classification_report, confusion_matrix

df = pd.read_csv("data/plant_data.csv")
X = df[["temp", "pressure", "vibration"]]
y = df["fault"]

model = joblib.load("models/model_iforest.pkl")
pred = model.predict(X)  # -1 anomaly, 1 normal
pred_fault = (pred == -1).astype(int)

print("Confusion matrix:\n", confusion_matrix(y, pred_fault))
print("\nReport:\n", classification_report(y, pred_fault, digits=3))
