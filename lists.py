numbers = [10, 20, 30, 40]
names = ["Asha", "Ravi", "Meena"]
mixed = [1, "hello", 3.5, True]      # different types are allowed
empty = []
from_text = list("abc")               # ['a', 'b', 'c']
from_range = list(range(1, 6))        # [1, 2, 3, 4, 5]
nested = [[1, 2], [3, 4]]             # a list inside a list

print(type(from_text))                  # <class 'list'>
print(len(names))                   # 4