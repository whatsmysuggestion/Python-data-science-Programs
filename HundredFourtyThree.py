from PIL import Image 

def main(): 
	try: 
	 
		img = Image.open("dummy.png") 
		width, height = img.size 
		
		area = (0, 0, width/2, height/2) 
		img = img.crop(area) 
		
	 
		img.save("dummy1.png") 
		
	except IOError: 
		pass

if __name__ == "__main__": 
	main() 

