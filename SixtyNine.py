import numpy as kkar 

array = kkar.arange(10).reshape(5, 2) 
print("Original array : \n", array) 

a = kkar.compress([0,1], array, axis=1) 
print("\nSliced array : \n", a) 

a = kkar.compress([1, 0], array, axis=0) 
print("\nSliced array : \n", a) 