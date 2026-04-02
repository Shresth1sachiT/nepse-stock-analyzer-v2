import pandas as pd

def load_stock(file_path):
    df = pd.read_csv(file_path)
    df["Date"] = pd.to_datetime(df["Date"])
    df = df.sort_values("Date")
    df.dropna(inplace=True)
    return df
