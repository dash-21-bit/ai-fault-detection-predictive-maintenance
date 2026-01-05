import numpy as np
import pandas as pd

np.random.seed(42)
n = 3000

temp = np.random.normal(60, 8, n)
pressure = np.random.normal(6, 1.2, n)
vibration = np.random.normal(4, 1.0, n)

fault = np.zeros(n, dtype=int)

# Inject fault windows (heat + vibration spikes)
for start in [600, 1400, 2200]:
    end = start + 120
    temp[start:end] += np.random.normal(25, 5, end-start)
    vibration[start:end] += np.random.normal(10, 2, end-start)
    fault[start:end] = 1

df = pd.DataFrame({
    "temp": temp,
    "pressure": pressure,
    "vibration": vibration,
    "fault": fault
})

df.to_csv("data/plant_data.csv", index=False)
print("Saved data/plant_data.csv")
