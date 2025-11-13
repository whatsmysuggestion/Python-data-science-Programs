from PIL import Image 

def main(): 
	try: 
	
		img = Image.open("dummy.png")  
		img = img.rotate(45) 
		img.save("rotated_picture.png") 
	except IOError: 
		pass

if __name__ == "__main__": 
	main()