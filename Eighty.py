import numpy as kkar 

 
arr = kkar.arange(5) 
print("arr : \n", arr) 
print("Shape : ", arr.shape) 

 

object = 2
a = kkar.delete(arr, object) 
print("\ndeleteing arr 2 times : \n", a) 
print("Shape : ", a.shape) 

object = [1, 2] 
b = kkar.delete(arr, object) 
print("\ndeleteing arr 3 times : \n", b) 
print("Shape : ", b.shape) 