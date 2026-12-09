s = {1, 2, 3}
s.add(4)               # {1, 2, 3, 4}
s.add(2)               # no change (already there)
s.update([5, 6, 7])    # add many
s.remove(7)            # error if missing
s.discard(99)          # no error if missing
item = s.pop()         # removes an arbitrary item
s.clear()              # empty set

s = {1, 2, 3}
print(2 in s)          # True    (fast membership test)
print(len(s))          # 3
for n in s:            # loop works, order is not fixed
    print(n)