import os
import matplotlib.pyplot as plt
import seaborn as sns

def plot_price(df, name):
    os.makedirs("results/plots", exist_ok=True)
    plt.figure()
    plt.plot(df["Date"], df["Close"])
    plt.title(f"{name} Price Trend")
    plt.xlabel("Date")
    plt.ylabel("Price")
    plt.savefig(f"results/plots/{name}_price.png")
    plt.close()

def plot_moving_average(df, name):
    os.makedirs("results/plots", exist_ok=True)
    plt.figure()
    plt.plot(df["Date"], df["Close"], label="Close")
    plt.plot(df["Date"], df["MA30"], label="MA30")
    plt.plot(df["Date"], df["MA100"], label="MA100")
    plt.legend()
    plt.title(f"{name} Moving Average")
    plt.savefig(f"results/plots/{name}_ma.png")
    plt.close()

def plot_distribution(df, name):
    os.makedirs("results/plots", exist_ok=True)
    plt.figure()
    sns.histplot(df["Close"], bins=30)
    plt.title(f"{name} Price Distribution")
    plt.savefig(f"results/plots/{name}_dist.png")
    plt.close()
