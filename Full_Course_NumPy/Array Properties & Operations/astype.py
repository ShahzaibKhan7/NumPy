import numpy as np
# astype is a method in NumPy that allows you to change the data type of an array. It returns a new array with the specified data type, leaving the original array unchanged.

arr = np.array([1.2, 2.5, 3.8])
print(arr.dtype)  # Output: float64

# Convert the array to integer type
int_arr = arr.astype(int)
print(int_arr) 
print(int_arr.dtype)  # Output: int32 or int64 depending on the platform