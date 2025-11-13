import numpy as kkar 

 
array = [[5, 6, 2, 7, 1],[4, 9, 2, 9, 3]] 
print("Original array : \n", array) 

 
print("\nTaking Indices\n", kkar.take(array, [0, 4])) 

 
print("\nTaking Indices\n", kkar.take(array, [0, 4], axis = 1)) 
