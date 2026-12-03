# Flattening array - converting a multi-dimensional array into a one-dimensional array.

'''
.ravel() - It returns a view of the original array whenever possible. If the original array is modified, the flattened array will also be modified.
.flatten() - returns a flattened array. It always returns a copy of the original array. If the original array is modified, the flattened array will not be affected.
'''
import numpy as np
arr = np.array([[1, 2, 3], [4, 5, 6]])

print(arr.ravel())  # Output: [1 2 3 4 5 6]
print(arr.flatten())  # Output: [1 2 3 4 5 6]