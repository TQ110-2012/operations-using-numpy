import numpy as np

# 1. Creating an Array
# Creating a 1D array from a list
arr = np.array([10, 20, 30, 40, 50])
print(f"Original Array: {arr}")

# 2. Basic Arithmetic (Element-wise)
print(f"Add 5: {arr + 5}")
print(f"Multiply by 2: {arr * 2}")

# 3. Statistical Operations
print(f"Mean (Average): {np.mean(arr)}")
print(f"Max Value: {np.max(arr)}")
print(f"Sum of all elements: {np.sum(arr)}")

# 4. Reshaping
# Changing a 1D array into a 2D matrix (2 rows, 3 columns)
# Note: I'll use a new range for this example
matrix = np.arange(1, 7).reshape(2, 3)
print("\n2x3 Matrix:\n", matrix)

# 5. Slicing
# Get the first three elements
print(f"\nFirst three elements: {arr[:3]}")
