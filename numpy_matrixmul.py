import numpy as np

A = np.array([[1, 2], [3, 4]])
B = np.array([[5, 6], [7, 8]])

print(A * B)    # element by element
# [[ 5 12]
#  [21 32]]
print(A @ B)    # true matrix multiplication
# [[19 22]
#  [43 50]]