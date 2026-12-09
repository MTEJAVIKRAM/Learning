nums = [5, 3, 8, 1]

print(sorted(nums))                # [1, 3, 5, 8]   new list, original unchanged
print(sorted(nums, reverse=True))  # [8, 5, 3, 1]
print(nums)                        # [5, 3, 8, 1]

nums.sort()                        # changes the original list
print(nums)                        # [1, 3, 5, 8]
nums.reverse()                     # [8, 5, 3, 1]

words = ["banana", "kiwi", "apple"]
print(sorted(words, key=len))                    # ['kiwi', 'apple', 'banana']
print(sorted(words, key=lambda w: w[-1]))        # sort by last letter 



colors = ["red", "green", "blue"]

for color in colors:
    print(color)

for i in range(len(colors)):
    print(i, colors[i])

for i, color in enumerate(colors):          # best way to get index and value
    print(i, color)                         # 0 red, 1 green, 2 blue

for i, color in enumerate(colors, start=1):
    print(i, color)                         # 1 red, 2 green, 3 blue

names = ["Asha", "Ravi"]
ages = [25, 30]
for name, age in zip(names, ages):          # walk two lists together
    print(name, age)



numbers = []
for i in range(3):
    value = int(input("Enter a number: "))
    numbers.append(value)         # collect user input
print(numbers)