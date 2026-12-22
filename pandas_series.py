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