from PIL import Image 
import matplotlib.pyplot as plt 

 
img = Image.open('dummy.png') 

 
img.thumbnail((50, 50), Image.HUFFMAN_ONLY)
imgplot = plt.imshow(img) 
plt.show()