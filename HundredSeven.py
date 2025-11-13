from numpy import poly1d
 
somePolynomial = poly1d([1,2,3])
 
print(somePolynomial)
 
print("\nSquaring the polynomial: \n")
print(somePolynomial* somePolynomial)

 
print("\nIntegrating the polynomial: \n")
print(somePolynomial.integ(k=3))

 
print("\nFinding derivative of the polynomial: \n")
print(somePolynomial.deriv())

 
print("\nSolving the polynomial for 2: \n")
print(somePolynomial(2))