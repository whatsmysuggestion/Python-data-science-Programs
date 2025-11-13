import random 
import matplotlib.pyplot as plt 

fig = plt.figure() 

 
def get_graphs(): 
	xs =[] 
	ys =[] 
	for i in range(10): 
		xs.append(i) 
		ys.append(random.randrange(10)) 
	return xs, ys 

 
ax1 = fig.add_subplot(221) 
ax2 = fig.add_subplot(222) 
ax3 = fig.add_subplot(223) 
ax4 = fig.add_subplot(224) 

  
x, y = get_graphs() 
ax1.plot(x, y) 
ax1.tick_params(axis ='both', which ='both', length = 0) 

 
x, y = get_graphs() 
ax2.plot(x, y) 
ax2.axes.get_xaxis().set_visible(False) 
ax2.axes.get_yaxis().set_visible(False) 

 
x, y = get_graphs() 
ax3.plot(x, y) 
ax3.yaxis.set_major_formatter(plt.NullFormatter()) 
ax3.xaxis.set_major_formatter(plt.NullFormatter()) 

 
x, y = get_graphs() 
ax4.plot(x, y) 
ax4.tick_params(axis ='x', rotation = 95) 
ax4.tick_params(axis ='y', rotation =-45) 
	
plt.show() 