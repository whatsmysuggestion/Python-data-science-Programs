from scipy import linalg
import numpy as np
 
arr = np.array([[5,4],[6,3]])
 
eg_val, eg_vect = linalg.eig(arr)
 
print(eg_val)
 
print(eg_vect)
