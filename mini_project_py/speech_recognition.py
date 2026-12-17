"""
import speech_recognition as sr
r=sr.Recognizer()
with sr.Microphone () as s:
    print("speak now....")
    audio=r.listen(s)
    t=r.recognizze_google(audio)
    print("you said : ",t)

"""


