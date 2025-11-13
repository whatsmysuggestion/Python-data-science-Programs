import numpy as kkar 

array = kkar.arange(10).reshape(5, 2) 
print("Original array : \n", array) 

a = kkar.mod(array, 4) !=0 
print("\nArray Condition a : \n", a)  
print("\nElements that satisfy conditon a : \n", kkar.extract(a, array)) 



b = array - 4 == 1 
print("\nArray Condition b : \n", b)   
print("\nElements that satisfy conditon b : \n", kkar.extract(b, array)) 
