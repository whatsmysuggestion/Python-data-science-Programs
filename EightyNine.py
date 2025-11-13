 
import matplotlib.pyplot as plt 
import matplotlib.image as img 

 
im = img.imread('dummy.png') 

 
lum = im[:, :, 0] 

 
plt.imshow(lum) 

plt.show()