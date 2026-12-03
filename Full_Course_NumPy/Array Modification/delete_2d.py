import numpy as np
arr = np.array([[10, 20, 30], [40, 50, 60]])

new_arr = np.delete(arr, 1, axis=0)  # Delete the second row (index 1)
print(new_arr)  # Output: [[10 20 30]]