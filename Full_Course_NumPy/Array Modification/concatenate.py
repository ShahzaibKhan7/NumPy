import numpy as np
'''
np.concatenate((array1, array2, ...), axis=0) - Join a sequence of arrays along an existing axis.
If axis is None, arrays are flattened before use.   
'''
array_1 = np.array([1, 2, 3])
array_2 = np.array([4, 5, 6])

# Concatenate the two arrays
concatenated_array = np.concatenate((array_1, array_2))
print(concatenated_array)  # Output: [1 2 3 4