'''
Reshape and Reshape-like Operations
reshape (rows, columns) - specify new shape if dimensions match
'''
import numpy as np
arr = np.arange(12).reshape(3, 4)
print(arr)


arr2 = np.array([10, 20, 30, 40, 50, 60])
reshaped_arr2 = arr2.reshape(2, 3)  # Reshape to 2 rows and 3 columns
print(reshaped_arr2)

# reshape does not create copy of the original array, it returns a view of the original array with the new shape. If you modify the reshaped array, it will affect the original array as well.