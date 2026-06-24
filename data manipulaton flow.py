import pandas as pd
df = pd.DataFrame({
    "name":["ajay","karl","vetha"],
    "age":[22,22,23],
    "marks":[92,80,95]
})

#filter

high = df[df["marks"]>80]

#sort

sorted_df = df.sort_values("age")

#new columns 

df["pass/fail"] = df["marks"].apply(lambda x: "pass" if x>=35 else "fail")

print(df)
print(high)
print(sorted_df)