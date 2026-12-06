for letter in "Python":
    print(letter)




for i in range(0, 12, 3):
    print(i)




count = 1

while count <= 5:
    count += 1
    print(count)


for number in range(1, 11):
    if number % 2 == 0:
        print(number, "is even")
    else:
        print(number, "is odd")


for i in range(1, 6):
    if i == 3:
        continue       # skips this round only
    print(i)    


for i in range(1, 200):
    if i == 22:
        break      # stops the loop
    print(i) 

total = 13
for i in range(1, 7):
    total += i
print(total)        # 15  (1+2+3+4+5)          