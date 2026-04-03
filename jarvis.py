import speech_recognition as sr
import pyttsx3
import datetime
import webbrowser
import musicLibrary

engine = pyttsx3.init()

def speak(text):
    engine.say(text)
    engine.runAndWait()

def processCommand(command):
    command=command.lower()
    if "open google" in command:
        webbrowser.open("https://www.google.com/")
    elif "open whatsapp" in command:
        webbrowser.open("https://wa.me/7255937246")
    elif "open youtube" in command:
        webbrowser.open("https://www.youtube.com/")
    elif "open instagram" in command:
        webbrowser.open("https://www.instagram.com/prachihihi76")
    elif command.startswith("play"):
        song=command.replace("play", "").strip()
        if song in musicLibrary.music:
            link=musicLibrary.music[song]
            webbrowser.open(link)
        else:
            speak("Song not found")

if __name__=="__main__":
    speak("Initializing Jarvis....")
    while True:
    #Listen for the wake word "Jarvis"
    #obtain audio from the microphone
        r=sr.Recognizer()
        try:
            with sr.Microphone() as source:
                print("Listening...")
                audio=r.listen(source,timeout=2,phrase_time_limit=1)
                word=r.recognize_google(audio)
            if "jarvis" in word.lower():
                speak("Ya")
            #Listen for command
                with sr.Microphone() as source:
                    print("Jarvis Active...")
                    audio=r.listen(source)
                    command=r.recognize_google(audio)
                    processCommand(command)

        except Exception as e:
            print("Error: {0}",format(e))
    #recognize speech using Sphinx
   