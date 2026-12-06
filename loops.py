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
print(total)        



answer = input("Continue? (yes/no): ")
if answer.lower() == "yes":
    print("Continuing")




# Print numbers 1 to 15 with labels
for n in range(1, 16):
    if n % 15 == 0:
        print(n, "FizzBuzz")
    elif n % 3 == 0:
        print(n, "Fizz")
    elif n % 5 == 0:
        print(n, "Buzz")
    else:
        print(n)





#practise problem 3
while True:
    age = input("Enter your age: ")
    if not age.isdigit():
        print("Digits only, try again")
        continue
    age = int(age)
    if age >= 18:
        print("Adult")
    else:
        print("Minor")
    break