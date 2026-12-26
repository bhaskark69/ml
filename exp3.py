import pandas as pd
df = pd.read_csv("mydata.csv")
print(df)
print(df.columns)
print(df.shape)
print(df.dtypes)
f1=df[df["gender"] == "M"]
