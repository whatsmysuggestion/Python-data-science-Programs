from PIL import Image 

 
im = Image.open(r"dummy.png") 
im1 = im.tobytes("xbm", "rgb") 
img = Image.frombuffer("L", (4, 4), im1, 'raw', "L", 0, 1)  
img2 = list(img.getdata()) 
print(img2) 