import numpy as kkar 

array = kkar.arange(12).reshape(3, 4) 
print("Original array : \n", array) 

 
print("\nArray being rotated 4 times : \n", kkar.rot90(array, 4)) 

 
print("\nRotated array : \n", kkar.rot90(array)) 

 
print("\nRotated array : \n", kkar.rot90(array, 2)) 