from gtts import gTTS 


import os 
mytext = 'hello welcome' 
language = 'ja' 
myobj = gTTS(text=mytext, lang=language, slow=True)  
myobj.save("welcome.mp3") 
#os.system("mpg321 welcome.mp3") 