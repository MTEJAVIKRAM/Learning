import numpy as np


m = np.arange(1, 13).reshape(3, 4)
print(m)
# [[ 1  2  3  4]
#  [ 5  6  7  8]
#  [ 9 10 11 12]]

print(m[1, 2])     # 7
print(m[0])        # [1 2 3 4]
print(m[:, 1])     # [ 2  6 10]
print(m[1:, 0:])
# [[ 7  8]
#  [11 12]]
print(m[m > 6])    # [ 7  8  9 10 11 12]   (boolean filtering)



a = np.array([1, 2, 3, 4])
s = a[1:3]
s[0] = 99
print(a)    # [ 1 99  3  4]   original changed