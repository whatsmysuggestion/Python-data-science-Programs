from scipy import linalg
import numpy as np
 
two_d_array = np.array([ [4,5], [3,2] ])
 
print(linalg.inv( two_d_array ))