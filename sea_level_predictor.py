import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from scipy.stats import linregress


def draw_plot():
    # Read data from file
    data = pd.read_csv("epa-sea-level.csv")

    # Create scatter plot
    X = data["Year"]
    y = data["CSIRO Adjusted Sea Level"]
    plt.figure(figsize=(10, 6))
    plt.scatter(X, y, alpha=0.6)

    # Create first line of best fit
    slope, intercept, *_ = linregress(X, y)
    years_extended = np.arange(X.min(), 2051)
    line = slope * years_extended + intercept

    plt.plot(years_extended, line, "r")

    # Create second line of best fit
    mask = X >= 2000
    X2 = X[mask]
    y2 = y[mask]
    years_extended2 = np.arange(2000, 2051)
    slope2, intercept2, *_ = linregress(X2, y2)
    line2 = slope2 * years_extended2 + intercept2
    plt.plot(years_extended2, line2, "g")

    # Add labels and title
    plt.xlabel("Year")
    plt.ylabel("Sea Level (inches)")
    plt.title("Rise in Sea Level")

    # Save plot and return data for testing (DO NOT MODIFY)
    plt.savefig("sea_level_plot.png")
    return plt.gca()
