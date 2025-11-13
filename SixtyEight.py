import numpy as kkar 

a = kkar.arange(5) 
kkar.put(a, 22, -5, mode='clip') 
print("After put : \n", a) 
