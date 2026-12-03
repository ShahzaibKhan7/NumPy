import numpy as np
'''
np.delete(arr, obj, axis=None) - Return a new array with sub-arrays along an axis deleted.
If axis is None, the input array is flattened first.
'''
arr = np.array([10, 20, 30, 40, 50, 60])
# Delete a single value
new_arr = np.delete(arr, 2, axis=None)  # Delete the value at index 2
print(new_arr)  # Output: [10 20 40 50 60]