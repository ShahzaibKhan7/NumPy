# shape property of an array returns a tuple representing the dimensions of the array. For example, if you have a 2D array with 2 rows and 3 columns, the shape property will return (2, 3).

import numpy as np
arr = np.array([[1, 2, 3], [4, 5, 6]])
print(arr.shape)  # Output: (2, 3)