import numpy as kkar 

print("Finite : ", kkar.isfinite(1), "\n") 

print("Finite : ", kkar.isfinite(0), "\n") 

 
print("Finite : ", kkar.isfinite(kkar.nan), "\n") 

 
print("Finite : ", kkar.isfinite(kkar.inf), "\n") 

#print("Finite : ", kkar.isfinite(-kkar.inf), "\n")