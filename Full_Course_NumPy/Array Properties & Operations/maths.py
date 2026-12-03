import numpy as np

arr = np.array([1, 2, 3, 4, 5])

# sum() method returns the sum of all the elements in the array. For example, if you have an array [1, 2, 3, 4, 5], the sum() method will return 15.
print(arr.sum())  # Output: 15

# mean() method returns the average of all the elements in the array. For example, if you have an array [1, 2, 3, 4, 5], the mean() method will return 3.0.
print(arr.mean())  # Output: 3.0

# std() method returns the standard deviation of all the elements in the array. For example, if you have an array [1, 2, 3, 4, 5], the std() method will return approximately 1.4142135623730951.
print(arr.std())  # Output: 1.4142135623730951 

# min() method returns the minimum value in the array. For example, if you have an array [1, 2, 3, 4, 5], the min() method will return 1.
print(arr.min())  # Output: 1 

# max() method returns the maximum value in the array. For example, if you have an array [1, 2, 3, 4, 5], the max() method will return 5.
print(arr.max())  # Output: 5  

# argmin() method returns the index of the minimum value in the array. For example, if you have an array [1, 2, 3, 4, 5], the argmin() method will return 0.
print(arr.argmin())  # Output: 0 

# argmax() method returns the index of the maximum value in the array. For example, if you have an array [1, 2, 3, 4, 5], the argmax() method will return 4.
print(arr.argmax())  # Output: 4  

# cumsum() method returns the cumulative sum of the elements in the array. For example, if you have an array [1, 2, 3, 4, 5], the cumsum() method will return [1, 3, 6, 10, 15].
print(arr.cumsum())  # Output: [ 1  3  6 10 15] 

# cumprod() method returns the cumulative product of the elements in the array. For example, if you have an array [1, 2, 3, 4, 5], the cumprod() method will return [1, 2, 6, 24, 120].
print(arr.cumprod())  # Output: [  1   2   6  24 120]

print (arr + 5)  # Output: [ 6  7  8  9 10]
print (arr - 5)  # Output: [-4 -3 -2 -1  0]
print (arr * 5)  # Output: [ 5 10 15 20 25]
print (arr / 5)  # Output: [0.2 0.4 0.6 0.8 1. ]
print (arr ** 2)  # Output: [ 1  4  9 16 25]
