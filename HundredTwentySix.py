import re 

 
p = re.compile('[a-e]')  
print(p.findall("hello hi end of the program")) 