import pandas as pd

def add_features(df: pd.DataFrame, window: int = 10) -> pd.DataFrame:
    out = df.copy()
    for col in ["temp", "pressure", "vibration"]:
        out[f"{col}_roll_mean"] = out[col].rolling(window, min_periods=1).mean()
        out[f"{col}_roll_std"] = out[col].rolling(window, min_periods=1).std().fillna(0)
        out[f"{col}_diff"] = out[col].diff().fillna(0)
    return out
