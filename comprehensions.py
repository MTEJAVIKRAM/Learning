squares = []                                  # the long way
for n in range(1, 6):
    squares.append(n * n)

squares = [n * n for n in range(1, 6)]        # the comprehension way
print(squares)                                # [1, 4, 9, 16, 25]



evens = [n for n in range(1, 11) if n % 2 == 0]
print(evens)                                  # [2, 4, 6, 8, 10]

words = ["apple", "kiwi", "banana"]
print([w.upper() for w in words])             # ['APPLE', 'KIWI', 'BANANA']
print([len(w) for w in words])                # [5, 4, 6]
print([w for w in words if len(w) > 4])       # ['apple', 'banana']