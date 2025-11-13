import numpy as kkar 
 

print("Bool Value with axis = NONE : ", kkar.all([[True,False],[True,True]])) 

 
print("\nBool Value with axis = 0 : ", kkar.all([[True,False],[True,True]], axis = 0)) 

print("\nBool : ", kkar.all([-1, 4, 5])) 

 
print("\nBool : ", kkar.all([1.0, kkar.nan])) 

print("\nBool Value : ", kkar.all([[0, 0],[0, 0]])) 
