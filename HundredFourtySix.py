 
from PIL import Image 

 
im = Image.open(r"dummy.png").convert("L") 
im1 = Image.Image.getdata(im) 
print(im1) 
