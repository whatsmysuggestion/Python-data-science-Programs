import re 

  
p = re.compile('a*')
print(p.findall("ababbaabbb"))
