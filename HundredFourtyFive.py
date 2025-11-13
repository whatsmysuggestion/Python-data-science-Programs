from PIL import Image 

def main(): 
	try: 
	 
		img = Image.open("dummy.png") 	 
		img2 = Image.open("kkars.png") 
		img.paste(img2, (50, 50)) 
		
	 
		img.save("pasted_picture.png") 
		img.close()
		img2.close()
		
	except IOError: 
		print(IOError)

if __name__ == "__main__": 
	main() 
