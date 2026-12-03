'''
vstack() row wise stacking
hstack() column wise stacking
'''

import numpy as np
arr1 = np.array([[1, 2], [3, 4]])
arr2 = np.array([[5, 6], [7, 8]])

# Vertical stacking
vstacked = np.vstack((arr1, arr2))
print(vstacked)

# Horizontal stacking
hstacked = np.hstack((arr1, arr2))
print(hstacked)