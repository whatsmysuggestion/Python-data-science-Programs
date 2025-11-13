from scipy import integrate

 
result= integrate.quad(lambda x: x**2, 0,3)
print(result)
