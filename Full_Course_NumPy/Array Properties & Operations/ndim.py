# number of dimensions of an array. For example, if you have a 2D array, the ndim property will return 2.

import numpy as np
arr_1 = np.array([1, 2, 3])
arr_2 = np.array([[1, 2, 3], [4, 5, 6]])
arr_3 = np.array([[[1, 2], [3, 4]], [[5, 6], [7, 8]]])
print(arr_1.ndim)  # Output: 1
print(arr_2.ndim)  # Output: 2
print(arr_3.ndim)  # Output: 3