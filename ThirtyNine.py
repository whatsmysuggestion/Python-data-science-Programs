import pandas as pd
 
 
import numpy as np
 
 
dict = {'First Score':[1, 2, np.nan, 3],
        'Second Score': [4, np.nan, 5, 6],
        'Third Score':[7, 9, 8, 4],
        'Fourth Score':[np.nan, np.nan, np.nan, 6]}
 
 
df = pd.DataFrame(dict)
 
  
print(df.dropna())
 
