import pandas as pd 


data = pd.read_csv('alphabets.txt') 
print("Shape:", data.shape) 
print("\nFeatures:", data.columns) 
X = data[data.columns[:-1]] 
y = data[data.columns[-1]] 
print("\nFeature matrix:\n", X.head()) 
print("\nResponse vector:\n", y.head())
