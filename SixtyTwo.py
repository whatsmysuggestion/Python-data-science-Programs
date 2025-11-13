import numpy as kkar 

array = kkar.arange(12).reshape(3, 4) 
print("Original array : \n", array) 

 
a = kkar.place(array, array > 5, [15, 25, 35]) 
print("\nPutting up elements to array: \n", array) 


array1 = kkar.arange(6).reshape(2, 3) 
print("\n\nOriginal array1 : \n", array1) 

 
a = kkar.place(array1, array1>2, [44, 55]) 
print("\nPutting new elements to array1 : \n", array1) 