# np.nan_to_num(array, nan=0) - Replace NaN (Not a Number) values in the array with a specified value (default is 0). This function returns a new array with NaN values replaced.

import numpy as np

array = np.array([1, 2, np.nan, 4, np.nan])

cleaned_array = np.nan_to_num(array, nan=0)  # Replace NaN with 0
print(cleaned_array)  # Output: [1. 2. 0. 4. 0.]
