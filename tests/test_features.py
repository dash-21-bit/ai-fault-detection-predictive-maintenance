import pandas as pd
from src.features import add_features

def test_add_features_adds_columns():
    df = pd.DataFrame({"temp":[1,2], "pressure":[1,1], "vibration":[0,1]})
    f = add_features(df, window=2)
    assert "temp_roll_mean" in f.columns
    assert "pressure_roll_std" in f.columns
    assert "vibration_diff" in f.columns
