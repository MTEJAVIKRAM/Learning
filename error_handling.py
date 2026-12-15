a=23
#print(b)

try:
    print("b") # risky code
except:
    print("error")
else:
    print("no error")
finally:
    print("always")


try:
    print("b=2")
except TypeError:
    print("Type Error")
except ValueError:
    print("Value Error")
