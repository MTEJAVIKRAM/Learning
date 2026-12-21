import numpy as np

a = np.array([10, 20, 30, 40])
print(a)          # [10 20 30 40]
print(type(a))    # <class 'numpy.ndarray'>

print(np.zeros((2, 3)))
# [[0. 0. 0.]
#  [0. 0. 0.]]

print(np.ones(3))              # [1. 1. 1.]
print(np.full((2, 2), 7))
# [[7 7]
#  [7 7]]

print(np.arange(0, 10, 2))     # [0 2 4 6 8]         (step size 2)
print(np.linspace(0, 1, 5))    # [0.   0.25 0.5  0.75 1.  ]  (5 equal points)
print(np.eye(3))
# [[1. 0. 0.]
#  [0. 1. 0.]
#  [0. 0. 1.]]