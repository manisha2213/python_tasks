import numpy as np

matrix = np.arange(1, 26).reshape(5, 5)
diagonal_elements = np.diag(matrix)
diagonal_sum = np.sum(diagonal_elements)

print("Matrix:\n", matrix)
print("Diagonal elements:", diagonal_elements)
print("Sum of diagonal elements:", diagonal_sum)


synopses:

Ex–5: NumPy Array Manipulation
Using the NumPy library, a 5×5 matrix containing values from 1 to 25 is created. The diagonal elements of the matrix are extracted, and their sum is calculated. This shows the use of array creation, indexing, and mathematical operations with NumPy.



