import pytesseract	 
from PIL import Image	 
# converts the text to speech 
import pyttsx3		 
from googletrans import Translator	 
img = Image.open('text1.png')	 
print(img)						 
pytesseract.pytesseract.tesseract_cmd ='C:/Program Files (x86)/Tesseract-OCR/tesseract.exe'
result = pytesseract.image_to_string(img) 
with open('abc.txt',mode ='w') as file:	 
				file.write(result) 
				print(result) 
				
p = Translator()					 
k = p.translate(result,dest='german')	 
print(k) 
engine = pyttsx3.init() 
engine.say(k)							 
engine.runAndWait() 
