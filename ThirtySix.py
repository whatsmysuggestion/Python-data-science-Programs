import pandas as pd 
 
data = pd.read_csv("abc.csv", index_col ="Name")
 
row2 = data.iloc[3]  
 
print(row2)
