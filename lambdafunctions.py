numbers = [1, 2, 3, 4, 5, 6]

print(list(map(lambda n: n * 2, numbers)))          # [2, 4, 6, 8, 10, 12]  (apply to every item)
print(list(filter(lambda n: n % 2 == 0, numbers)))  # [2, 4, 6]             (keep items that pass)

words = ["banana", "Ages", "kiwi", "apple"]
print(sorted(words, key=lambda w: len(w)))          # ['kiwi', 'apple', 'banana']  (sort by length)


add = lambda a, b: a + b
print(add(3, 4))                                 # 7

greet = lambda name: f"Hello, {name}!"
print(greet("Asha"))                             # Hello, Asha!

is_even = lambda n: n % 2 == 0
print(is_even(6))                                # True

bigger = lambda a, b: a if a > b else b          # with a one-line condition
print(bigger(8, 3))                              # 8

default = lambda x, y=10: x + y                  # default value
print(default(5))                                # 15

print((lambda x: x * 3)(4))                      # 12  (call it immediately)