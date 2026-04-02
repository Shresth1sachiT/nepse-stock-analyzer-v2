def add_indicators(df):
    df["Daily_Return"] = df["Close"].pct_change()
    df["MA30"] = df["Close"].rolling(30).mean()
    df["MA100"] = df["Close"].rolling(100).mean()
    return df
