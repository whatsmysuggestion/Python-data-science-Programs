import matplotlib.pyplot as plt 

 
from PIL import Image 

 
img = Image.open('dummy.png') 

img.thumbnail((30, 30), Image.HUFFMAN_ONLY)

 
imgplot = plt.imshow(img, interpolation ='bicubic') 

plt.show()