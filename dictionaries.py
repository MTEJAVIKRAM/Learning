student = {"name": "Asha", "age": 25, "city": "Hyderabad"}
empty = {}
from_args = dict(name="Asha", age=25)
from_pairs = dict([("a", 1), ("b", 2)])           # {'a': 1, 'b': 2}
from_zip = dict(zip(["x", "y"], [10, 20]))         # {'x': 10, 'y': 20}

print(type(student))                 # <class 'dict'>
print(student["name"])               # Asha
print(student.get("age"))            # 25
print(student.get("phone"))          # None          (no error)
print(student.get("phone", "N/A"))   # N/A           (custom default)
print(len(student))                  # 3

student["age"] = 26                   # update an existing key
student["phone"] = "98765"            # add a new key
student.update({"city": "Vizag", "grade": "A"})   # update/add many

removed = student.pop("phone")        # remove and return the value -> '98765'
student.pop("zip", None)              # safe: no error if the key is missing
del student["grade"]                  # delete a key
last = student.popitem()              # remove the last added pair -> ('city', 'Vizag')
print(student)                        # {'name': 'Asha', 'age': 26}
student.clear()                       # {}


students = {
    "s1": {"name": "Asha", "marks": 90},
    "s2": {"name": "Ravi", "marks": 72},
}
print(students["s1"]["name"])       # Asha
students["s2"]["marks"] = 80        # change a nested value
for sid, info in students.items():
    print(sid, info["name"], info["marks"])