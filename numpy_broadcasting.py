import numpy as np

m = np.array([[1, 2, 3],
              [4, 5, 6]])

print(m + np.array([10, 20, 30]))     # added to every row
# [[11 22 33]
#  [14 25 36]]

print(m + np.array([[100], [200]]))   # added down the columns
# [[101 102 103]
#  [204 205 206]]


#Aggregations and axis

print(m.sum())          # 21
print(m.sum(axis=0))    # [5 7 9]
print(m.sum(axis=1))    # [ 6 15]
print(m.mean())         # 3.5
print(m.max(axis=1))    # [3 6]
print(m.argmax())       # 5     (position of the largest value)