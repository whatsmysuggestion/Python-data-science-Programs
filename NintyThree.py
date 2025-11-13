from PIL import Image 
import matplotlib.pyplot as plt 

 
img = Image.open('dummy.png') 

img.thumbnail((30, 30), Image.HUFFMAN_ONLY)
 
imgplot = plt.imshow(img, interpolation ='sinc') 

plt.show()