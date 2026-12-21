import numpy as np

m = np.array([[1, 2, 3],
              [4, 5, 6]])
print(m.ndim)    # 2        (number of dimensions)
print(m.shape)   # (2, 3)   (2 rows, 3 columns)
print(m.size)    # 6        (total elements)
print(m.dtype)   # int64    (may be int32 on some setups)

print(np.array([1, 2.5, 3]))   # [1.  2.5 3. ]   (all become float)
print(m.astype(float))
# [[1. 2. 3.]
#  [4. 5. 6.]]