def greet():              # define: def, name, parentheses, colon
    print("Hello!")       # body: indented 4 spaces

greet()                   # call: runs the body -> Hello!
greet()                   # call again -> Hello!




# Docstring (a description of the function)

def greet():
    "Print a greeting"
    print("Hello!")

print(greet.__doc__)      # Print a greeting.