# Case Study 2: Problem Statement 
# Using the car_crashes dataset: 
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
import seaborn as sns

# Loading dataset
crashes=sns.load_dataset('car_crashes')
print(crashes.head(3))

# 1. Create a NumPy array of total crashes from the dataset. (2 M) 
total_crashes_np=crashes['total'].to_numpy()
print("Total crashes:",total_crashes_np)

# 2. Create a Series for alcohol-related crashes (alcohol). (5 M) 
alcohol_series=crashes['alcohol']
print("Alcohol_related crashes: ",alcohol_series[:10])

# 3. Check for missing values and fill missing entries in not_distracted using the column mean. (5 M) 
print("\n3. Missing values per column before filling:\n", crashes.isna().sum())
mean_not_distracted = crashes["not_distracted"].mean()
crashes["not_distracted"] = crashes["not_distracted"].fillna(mean_not_distracted)
print("Missing values in 'not_distracted' after filling:", crashes["not_distracted"].isna().sum())

# 4. Select all rows where speeding rate is greater than median
median_speeding = crashes["speeding"].median()
above_median_speeding = crashes[crashes["speeding"] > median_speeding]
print(f"\n4. Median speeding rate: {median_speeding}")
print(f"Rows with speeding greater than median: {len(above_median_speeding)}")
print(above_median_speeding[["total", "speeding", "alcohol"]].head(10))

# 5. Scatter plot of alcohol vs. speeding
plt.figure(figsize=(8, 5))
sns.scatterplot(data=crashes, x="alcohol", y="speeding", alpha=0.8)
plt.title("Alcohol-Related Crashes vs. Speeding Rate")
plt.xlabel("Alcohol-Related Crashes")
plt.ylabel("Speeding Rate")
plt.grid(True, linestyle="--", alpha=0.4)
plt.tight_layout()
plt.show()
