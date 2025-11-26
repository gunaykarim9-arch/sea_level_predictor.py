import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import linregress

def draw_plot():

    # Import data
    df = pd.read_csv("epa-sea-level.csv")

    # Create scatter plot
    plt.figure(figsize=(10,6))
    plt.scatter(df["Year"], df["CSIRO Adjusted Sea Level"], label="Sea Level Data")

    # Create first line of best fit (using all data)
    slope_all, intercept_all, r_value, p_value, std_err = linregress(df["Year"], df["CSIRO Adjusted Sea Level"])

    # Create x-values from the first year through 2050
    x_pred = pd.Series(range(1880, 2051))
    y_pred = slope_all * x_pred + intercept_all
    plt.plot(x_pred, y_pred, "r", label="Best Fit Line (1880-2050)")

    # Create second line of best fit (using data from year 2000 onward)
    df_2000 = df[df["Year"] >= 2000]
    slope_2000, intercept_2000, r_value, p_value, std_err = linregress(df_2000["Year"], df_2000["CSIRO Adjusted Sea Level"])

    x_pred_2000 = pd.Series(range(2000, 2051))
    y_pred_2000 = slope_2000 * x_pred_2000 + intercept_2000
    plt.plot(x_pred_2000, y_pred_2000, "green", label="Best Fit Line (2000-2050)")

    # Add labels and title
    plt.xlabel("Year")
    plt.ylabel("Sea Level (inches)")
    plt.title("Rise in Sea Level")
    plt.legend()

    # Save and return the plot
    plt.savefig("sea_level_plot.png")
    return plt.gca()

