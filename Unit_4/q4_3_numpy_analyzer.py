# Name: Yash Kumar Nirmalkar
# Roll Number (ERP): RU-25-11628
# Section: B
# Unit: 4 - File Handling & Introduction to NumPy
# Question: 4.3 - NumPy Numerical Weather/Sales Matrix Analyzer

import numpy as np

np.set_printoptions(precision=2, suppress=True, linewidth=100)
rng = np.random.default_rng(42)

# 1D array of 120 random daily sales values -> (30, 4) matrix
flat = rng.integers(200, 1000, size=120).astype(float)
flat[[5, 37, 64, 99]] = -1                       # inject invalid readings
data = flat.reshape(30, 4)                       # 30 days x 4 stores
weekly = data.reshape(3, 10, 4)                  # 3 blocks x 10 days x 4 stores
stores = ["Delhi", "Mumbai", "Raipur", "Pune"]

print("Shape of 1D array :", flat.shape)
print("Matrix shape      :", data.shape)
print("Weekly view shape :", weekly.shape)
print("First 5 days:\n", data[:5])

# Replace invalid values with masked column medians
mask = data < 0
print("\nInvalid readings at (day, store):", [(int(d), int(s)) for d, s in np.argwhere(mask)])
masked = np.ma.masked_less(data, 0)
col_median = np.ma.median(masked, axis=0).filled(0)
clean = np.where(mask, col_median, data)         # broadcasting (4,) over (30, 4)
print("Column medians used:", col_median)

print("\n--- Statistics ---")
print("Store-wise total :", clean.sum(axis=0))
print("Store-wise mean  :", clean.mean(axis=0))
print("Store-wise std   :", clean.std(axis=0))
print("Best day per store (argmax, 0-based):", clean.argmax(axis=0))
print("Day-wise total (first 5):", clean.sum(axis=1)[:5])
print("Day-wise mean  (first 5):", clean.mean(axis=1)[:5])
print("Best store overall:", stores[int(clean.sum(axis=0).argmax())])

print("\n--- Slicing ---")
print("Block 2 (days 11-20) total per store:", weekly[1].sum(axis=0))
print(f"Store '{stores[2]}' first 7 days:", clean[:7, 2])
print("Days 10-12, stores 1-2:\n", clean[9:12, 1:3])

print("\n--- Boolean indexing: outliers above 90th percentile ---")
p90 = np.percentile(clean, 90)
outliers = clean[clean > p90]
print(f"90th percentile = {p90:.2f}")
print("Outlier values:", np.sort(outliers))
print("Outlier count :", outliers.size)

print("\n--- Broadcasting ---")
share = clean / clean.sum(axis=0) * 100          # % share of each day in store total
print("Percentage share (first 3 days):\n", share[:3])
with_tax = clean * 1.18
print("Values with 18% tax (first 3 days):\n", with_tax[:3])
normalized = (clean - clean.mean(axis=0)) / clean.std(axis=0)
print("Z-score normalised (first 3 days):\n", normalized[:3])
print("Normalised column means (~0):", normalized.mean(axis=0))
