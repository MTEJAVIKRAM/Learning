import pandas as pd

s = pd.Series([10, 20, 30], index=["a", "b", "c"])
print(s)
# a    10
# b    20
# c    30
# dtype: int64

print(s["b"])        # 20   (by label)
print(s.iloc[0])     # 10   (by position)
print(s * 2)
# a    20
# b    40
# c    60
# dtype: int64

emp = pd.DataFrame({
    "name":   ["Asha", "Ravi", "Meena", "John"],
    "dept":   ["QA", "Dev", "QA", "Dev"],
    "salary": [50000, 70000, 65000, 60000],
    "age":    [25, 30, 28, 35]
})

print(emp)


s1 = pd.Series([1, 2, 3], index=["a", "b", "c"])
s2 = pd.Series([10, 20, 30], index=["b", "c", "d"])

print(s1 + s2)
# a     NaN
# b    12.0
# c    23.0
# d     NaN
# dtype: float64

print(s1.add(s2, fill_value=0))   # treat a missing label as 0
# a     1.0
# b    12.0
# c    23.0
# d    30.0
# dtype: float64

print(emp.query("age > 26 and dept == 'Dev'"))
#    name dept  salary  age
# 1  Ravi  Dev   70000   30
# 3  John  Dev   60000   35