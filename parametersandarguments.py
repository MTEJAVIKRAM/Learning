def greet(name):           # name is a parameter
    print(f"Hello, {name}!")

greet("Asha")              # "Asha" is an argument -> Hello, Asha!
greet("Ravi")              # Hello, Ravi!




def introduce(name, age):
    print(f"{name} is {age} years old")

introduce("Asha", 25)      # Asha is 25 years old
introduce(25, "Asha")      # 25 is Asha years old  (no error, wrong meaning)


def greet(name, greeting="Hello"):
    print(f"{greeting}, {name}!")

greet("Asha")                  # Hello, Asha!
greet("Asha", "Good morning")  # Good morning, Asha!
greet("Asha", greeting="Hi")   # Hi, Asha!



def add_print(a, b):
    print(a + b)            # shows the value, returns nothing

def add_return(a, b):
    return a + b            # gives the value back to the caller

x = add_print(3, 4)         # prints 7
print(x)                    # None
y = add_return(3, 4)
print(y)                    # 7