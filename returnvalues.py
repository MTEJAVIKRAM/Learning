def grade(marks):
    if marks >= 90:
        return "A"
    elif marks >= 75:
        return "B"
    elif marks >= 50:
        return "C"
    return "Fail"

print(grade(82))            
print(grade(30))        
print(grade(54))      

#Problem 2
def min_max(a, b, c):
    smallest = min(a, b, c)
    largest = max(a, b, c)
    return smallest, largest

low, high = min_max(5, 9, 2)
print(low, high)            # 2 9
print(min_max(5, 9, 2))     # (2, 9)


#Problem3
def is_even(n):
    return n % 2 == 0

print(is_even(8))           # True
print(is_even(7))           # False

if is_even(int(input("Enter Number:"))):
    print("Even number")
else :
    print("Odd number")


#Problem 3
def square(n):
    return n * n

def sum_of_squares(a, b):
    return square(a) + square(b)

print(sum_of_squares(3, 4)) 

#Problem 4
def factorial(n):
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result

print(factorial(5))         # 120
print(factorial(0))         # 1