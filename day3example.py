def get_grade(marks):
    """Return a grade for the marks."""
    if marks >= 90:
        return "A"
    elif marks >= 75:
        return "B"
    elif marks >= 50:
        return "C"
    return "Fail"

def read_marks(prompt):
    """Keep asking until the user types digits between 0 and 100."""
    while True:
        text = input(prompt)
        if not text.isdigit():
            print("Digits only, try again")
            continue
        value = int(text)
        if 0 <= value <= 100:
            return value
        print("Enter a value between 0 and 100")

name = input("Student name: ")
marks = read_marks("Marks: ")
print(f"{name} got grade {get_grade(marks)}")