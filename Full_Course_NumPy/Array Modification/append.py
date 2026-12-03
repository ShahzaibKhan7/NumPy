import numpy as np
arr = np.array([10, 20, 30, 40, 50, 60])

# Append a single value
new_arr = np.append(arr, 70)
print(new_arr)  # Output: [10 20 30 40 50 60 70]

new_arr2 = np.append(arr, [80, 90])  # Append multiple values
print(new_arr2)  # Output: [10 20 30 40 50 60 80 90]