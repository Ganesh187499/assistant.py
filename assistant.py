import speech_recognition as sr
import pyttsx3
import webbrowser
import datetime
import sys

# Initialize text-to-speech engine
engine = pyttsx3.init()

def speak(text):
    engine.say(text)
    engine.runAndWait()

def take_command():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        recognizer.pause_threshold = 1
        audio = recognizer.listen(source)
    try:
        print("Recognizing...")
        query = recognizer.recognize_google(audio, language='en-in')
        print(f"User said: {query}")
    except sr.UnknownValueError:
        print("Sorry, I did not understand that.")
        return ""
    except sr.RequestError:
        print("Could not request results; check your internet connection.")
        return ""
    return query.lower()

def run_assistant():
    speak("Hello! I am your voice assistant. How can I help you?")
    while True:
        query = take_command()

        if query == "":
            continue
        elif "open youtube" in query:
            speak("Opening YouTube")
            webbrowser.open("https://www.youtube.com")
        elif "open google" in query:
            speak("Opening Google")
            webbrowser.open("https://www.google.com")
        elif "what time is it" in query:
            strTime = datetime.datetime.now().strftime("%H:%M:%S")
            speak(f"The time is {strTime}")
        elif "exit" in query or "stop" in query or "quit" in query:
            speak("Goodbye!")
            sys.exit()
        else:
            speak("I can search that for you on Google.")
            webbrowser.open(f"https://www.google.com/search?q={query}")

if __name__ == "__main__":
    run_assistant()
