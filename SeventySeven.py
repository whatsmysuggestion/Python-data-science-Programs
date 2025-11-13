import numpy as kkar 

a = kkar.less([8., 2.], [5., 3.]) 
print("Not equal : \n", a, "\n") 

b = kkar.less([2, 2], [[1, 3],[1, 4]]) 
print("Not equal : \n", b, "\n") 

a = kkar.array([4,2]) 
b = kkar.array([6,2]) 

print("Is a lesser than b : ", a < b) 