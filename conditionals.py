marks = int(input("Enter your marks: "))

if marks >= 90:
    print("Grade A")
elif marks >= 75:
    print("Grade B")
elif marks >= 50:
    print("Grade C")
else:
    print("Fail")

age = 17
has_id = True

if age >= 18 and has_id:
    print("Entry allowed")
else:
    print("Entry denied")