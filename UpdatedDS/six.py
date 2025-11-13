import pandas as pd
 
 
data = {'Name':['a', 'b', 'c', 'd'],
        'Age':[27, 24, 22, 32],
        'Address':['Delhi', 'Kanpur', 'Allahabad', 'Kannauj'],
        'Qualification':['Msc', 'MA', 'MCA', 'Phd']}
 
 
df = pd.DataFrame(data)
 
 
print(df[['Name', 'Qualification']])