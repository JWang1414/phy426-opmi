"""
The goal of this script is to isolate regions of maximum and minimum contrast on the Ronchi rulings datasets.

Once that dataset has been minimized to something reasonable, a simple analysis can be done with in a spreadsheet
"""

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy.signal import find_peaks

# Define file paths
data_dir = "data/ronchi_rulings/"
file_name = "values200b.csv"
out_dir = "data/ronchi_rulings_out/"

# Load the csv grey value data
df = pd.read_csv(data_dir + file_name)

# Remove the first column; it is inaccurate and unneeded
gray_values = df["Gray_Value"].to_numpy()

# Find peaks
mean = np.mean(gray_values)
peak_indices, _ = find_peaks(gray_values, height=mean)
trough_indices, _ = find_peaks(-gray_values, height=-mean)

# Output updated dataset (with just the peaks)
all_indices = np.sort(np.concatenate((peak_indices, trough_indices)))
np.savetxt(out_dir + file_name, gray_values[all_indices], fmt="%.3f", delimiter=",")

# Plotting for debugging
plt.plot(gray_values)
plt.plot(all_indices, gray_values[all_indices])
plt.hlines(mean, 10, len(gray_values) - 10, linestyles="dashed")
plt.show()
