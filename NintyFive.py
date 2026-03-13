import matplotlib.pyplot as plt 
import pandas as pd 
import numpy as np 

ts = pd.Series(np.random.randn(10), index = pd.date_range(
								'1/1/2000', periods = 10))
ts = ts.cumsum()
ts.plot() 

plt.show() 