'''
array [start:stop:step] is a slicing operation in NumPy that allows you to extract a portion of an array. The start index is inclusive, the stop index is exclusive, and the step determines the stride between elements. For example, if you have an array arr = np.array([0, 1, 2, 3, 4, 5]), then arr[1:5:2] will return [1, 3], which includes elements at indices 1 and 3.

arr[start:end], strat to end -1
negative step, -1 reverse
'''

import numpy as np

arr = np.array([10, 20, 30, 40, 50])
print(arr[1:4])  # Output: [20 30 40]
print(arr[::2])  # Output: [10 30 50]
print(arr[::-1])  # Output: [50 40 30 20 10]
print(arr[1:4:2])  # Output: [20 40]
print (arr[-3:-1])  # Output: [30 40] 
  