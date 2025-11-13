from PIL import Image 

 
image = Image.open(r"dummy.png") 
MAX_SIZE = (100, 100) 

image.thumbnail(MAX_SIZE) 

 
image.save('pythonthumb.png') 
image.show() 