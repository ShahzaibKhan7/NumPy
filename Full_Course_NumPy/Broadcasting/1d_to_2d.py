import numpy as np

matrix = np.array([[1, 2, 3], [4, 5, 6]]) # 2d matrix
vector = np.array([10, 20, 30]) # 1d vector 

result = matrix + vector  # Broadcasting: add vector to each row of the matrix
print(result)  # Output: [[11 22 33] [14 25 36]]


