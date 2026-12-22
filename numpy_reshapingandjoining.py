import numpy as np

x = np.arange(6).reshape(2, 3)
print(x)
# [[0 1 2]
#  [3 4 5]]
print(x.T)          # transpose
# [[0 3]
#  [1 4]
#  [2 5]]
print(x.flatten())  # [0 1 2 3 4 5]

p = np.array([3, 1])
q = np.array([4, 2])
print(np.concatenate([p, q]))   # [3 1 4 2]
print(np.vstack([p, q]))
# [[3 1]
#  [4 2]]
print(np.sort(np.concatenate([p, q])))    # [1 2 3 4]
print(np.where(p > 2, "high", "low"))     # ['high' 'low']