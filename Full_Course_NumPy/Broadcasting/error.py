import numpy as np
arr1 = np.array([[1, 2, 3], [4, 5, 6]])
arr2 = np.array([1, 2])

result = arr1 + arr2  # Broadcasting: add arr2 to each row of arr1
print(result)  # Output: [[2 4 6] [5 7 9]]