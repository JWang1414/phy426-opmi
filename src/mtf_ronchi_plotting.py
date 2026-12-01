"""
This is a simple script to process and plot the MTF derived from the Ronchi rulings data
"""

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

# Define file paths
data_dir = "data/"
file_name = "mtf_ronchi.csv"
out_dir = "data/"

# Load the csv grey value data
df = pd.read_csv(data_dir + file_name)

# Process data
line_pairs = df["Line Pair"].unique()
contrast = []
uncertainties = []

for value in line_pairs:
    temp = df[df["Line Pair"] == value]

    # Compute the averages
    contrast.append([temp["Contrast"].mean(), temp["% Max Contrast"].mean()])

    # Compute the uncertainties
    contrast_uncertainty = temp["Uncertainty.2"].to_numpy()
    max_contrast_uncertainty = temp["Uncertainty.3"].to_numpy()
    contrast_uncertainty = np.sqrt(np.sum(np.square(contrast_uncertainty))) * 1 / 2
    max_contrast_uncertainty = (
        np.sqrt(np.sum(np.square(max_contrast_uncertainty))) * 1 / 2
    )
    uncertainties.append([contrast_uncertainty, max_contrast_uncertainty])

# Prepare the data for plotting
line_pairs = line_pairs.tolist()
contrast = np.array(contrast)
uncertainties = np.array(uncertainties)

# Generate plots
plt.errorbar(line_pairs, contrast[:, 0], yerr=uncertainties[:, 0], fmt=".")
plt.xlabel("Line Pairs per mm")
plt.ylabel("Absolute Contrast")
plt.tight_layout()
plt.savefig(out_dir + "absolute_mtf")
plt.clf()

plt.errorbar(line_pairs, contrast[:, 1], yerr=uncertainties[:, 1], fmt=".")
plt.xlabel("Line Pairs per mm")
plt.ylabel("Absolute Contrast / Max Contrast")
plt.tight_layout()
plt.savefig(out_dir + "adjusted_mtf")
