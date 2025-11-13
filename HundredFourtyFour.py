from PIL import Image 

def main(): 
	try: 
	 
		img = Image.open("dummy.png") 
		width, height = img.size 

		img = img.resize((int(width/2), int(height/2-0.5))) 
		
	 
		img.save("resized_picture.png") 
	except IOError: 
		pass

if __name__ == "__main__": 
	main() 