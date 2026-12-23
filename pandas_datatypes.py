import pandas as pd

raw = pd.DataFrame({
    "price": ["100", "250", "abc"],
    "date":  ["2026-01-05", "2026-02-10", "2026-03-15"]
})

raw["price"] = pd.to_numeric(raw["price"], errors="coerce")   # bad values become NaN
raw["date"]  = pd.to_datetime(raw["date"])
print(raw)
#    price       date
# 0  100.0 2026-01-05
# 1  250.0 2026-02-10
# 2    NaN 2026-03-15

print(raw.dtypes)
# price           float64
# date     datetime64[ns]    (the unit may show as [us] in pandas 3)
# dtype: object

print(raw["date"].dt.month)
# 0    1
# 1    2
# 2    3
# Name: date, dtype: int32