'''
np.insert(array, index, values, axis=None) - Insert values along the given axis before the given indices. If axis is None, the array is flattened first.
2d array - axis=0 (row-wise) - axis=1 (column-wise)
'''

import numpy as np
array = np.array([10, 20, 30, 40, 50])
print (array)  # Output: [10 20 30 40 50]

new_array = np.insert(array, 2, 25)  # Insert 25 at index 2
print(new_array)  # Output: [10 20 25 30 40 50]

