import pandas as pd 
import numpy as np
 
 
dict = {'First Score':[1, 2, np.nan, 3],
        'Second Score': [4, 5, 6, np.nan],
        'Third Score':[np.nan, 7, 8, 9]}
 
 
df = pd.DataFrame(dict) 
  
print(df.fillna(0))

 