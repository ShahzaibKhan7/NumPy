# np.isnan(array) - Check element-wise for NaN (Not a Number) values in the array. Returns a boolean array of the same shape, where True indicates the presence of NaN.

import numpy as np
arr = np.array([1, 2, np.nan, 4, np.nan])
nan_mask = np.isnan(arr)
print(nan_mask)  # Output: [False False  True False  True]