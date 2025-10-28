import pandas as pd
print("Extract data")
data={
    'id':[101,102,103],
    'name':["roshan","rajesh","avinash"],
    "age":[21,22,22]
}
df=pd.DataFrame(data)
print(df)