from src.load_data import load_stock
from src.indicators import add_indicators
from src.visualization import *

stocks = {
    "NABIL": "data/NABIL.csv",
    "NICA": "data/NICA.csv"
}

for name, path in stocks.items():
    df = load_stock(path)
    df = add_indicators(df)

    plot_price(df, name)
    plot_moving_average(df, name)
    plot_distribution(df, name)

print("Analysis Complete. Check results folder.")
