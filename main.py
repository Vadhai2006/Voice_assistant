import speech_recognition as sr
import webbrowser
import musiclibrary
import pyttsx3

recognizer = sr.Recognizer()
engine = pyttsx3.init()
def speak(text):
    engine.say(text)
    engine.runAndWait()

def processcommand(c):
   if "google" in c.lower():
      print("opening google...")
      webbrowser.open("https://www.google.com")
   elif "youtube" in c.lower():
      webbrowser.open("https://youtube.com")
   elif "linkedin" in c.lower():
      webbrowser.open("https://linkedin.com")
   elif c.lower().startswith("play"):
      song = c.lower().split(" ")[1]
      link = musiclibrary.music[song]
      webbrowser.open(link)
      

if __name__ == "__main__":
    speak(" hi, how can i help you")
    # listen for the word "jarvis"
    # obtain audio from the microphone
    while True:
        r = sr.Recognizer()
        
        print("recognizing")
        try:
           with sr.Microphone() as source:
              print("listening!")
              audio = r.listen(source , timeout = 2)
              word= r.recognize_google(audio)
              if(word.lower()== "jarvis"):
               speak("yaa")
             # listen for command
              with sr.Microphone() as source:
                 print("jarvis active")
                 audio = r.listen(source)
                 command= r.recognize_google(audio)
                 print("command: ",command)

                 processcommand(command)
        except Exception as e:
         print("error; {0}".format(e))

