import pandas as pd 
  
df = pd.DataFrame({'Data': ['a', 'b', 'c', 'd', 
							'e', 'f', 'g']}) 
 
writer = pd.ExcelWriter('pandasEx.xlsx',engine ='xlsxwriter') 

 
df.to_excel(writer, sheet_name ='Sheet1') 

 
writer._save()
