# Simple Python Voice Assistant
import speech_recognition as sr
import pyttsx3
import datetime
import webbrowser
import os

# Initialize text-to-speech
engine = pyttsx3.init()

def speak(text):
    """Convert text to speech"""
    engine.say(text)
    engine.runAndWait()

def listen():
    """Listen for voice input and return as text"""
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("🎙️ Listening...")
        recognizer.pause_threshold = 1
        audio = recognizer.listen(source)

    try:
        print("⏳ Recognizing...")
        query = recognizer.recognize_google(audio, language="en-in")
        print(f"👤 You said: {query}\n")
    except sr.UnknownValueError:
        speak("Sorry, I didn't catch that.")
        return ""
    return query.lower()

def assistant(query):
    """Respond to user commands"""
    if "time" in query:
        now = datetime.datetime.now().strftime("%H:%M:%S")
        speak(f"The time is {now}")

    elif "open youtube" in query:
        speak("Opening YouTube")
        webbrowser.open("https://youtube.com")

    elif "open google" in query:
        speak("Opening Google")
        webbrowser.open("https://google.com")

    elif "play music" in query:
        speak("Playing music from your system")
        music_dir = "C:\\Users\\Public\\Music"  # change path as needed
        songs = os.listdir(music_dir)
        if songs:
            os.startfile(os.path.join(music_dir, songs[0]))

    elif "your name" in query:
        speak("I am your Python voice assistant!")

    elif "exit" in query or "bye" in query:
        speak("Goodbye! Have a nice day.")
        exit()

    else:
        speak("I'm not sure how to do that yet, but I'm learning!")

def main():
    speak("Hello! I'm your Python voice assistant. How can I help you?")
    while True:
        query = listen()
        if query:
            assistant(query)

if __name__ == "__main__":
    main()
