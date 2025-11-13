import pandas as pd
 
data = pd.read_csv("abc.csv", index_col ="Name") 
 
first = data["Age"] 

print(first)
 
