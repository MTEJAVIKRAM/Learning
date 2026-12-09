point = (10, 20)
colors = ("red", "green", "blue")
empty = ()
single = (5,)              # the comma makes it a tuple
not_tuple = (5)            # just the number 5
no_brackets = 1, 2, 3      # also a tuple

print(type(single))        # <class 'tuple'>
print(type(not_tuple))     # <class 'int'>

print(colors[0])           # red
print(colors[-1])          # blue
print(colors[1:])          # ('green', 'blue')
print(len(colors))         # 3
print("red" in colors)     # True
print((1, 2) + (3,))       # (1, 2, 3)
print((0,) * 3)            # (0, 0, 0)
print(tuple([1, 2, 3]))    # (1, 2, 3)   
print(list((1, 2, 3)))     # [1, 2, 3]   

t = (1, 2, 2, 3)
print(t.count(2))          # 2
print(t.index(2))          # 1 considers 1st index