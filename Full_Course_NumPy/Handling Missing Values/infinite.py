# np.isinf() 10*1000
# 1/0

import numpy as np
arr = np.array([1, 2, np.inf, 4, -np.inf])
inf_mask = np.isinf(arr)
print(inf_mask)  # Output: [False False  True False  True]
