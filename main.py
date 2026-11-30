import os
import webbrowser
import pyttsx3
import datetime


engine = pyttsx3.init()

def speak(text):
    engine.say(text)
    engine.runAndWait()

print("-----JARVIS STARTED-----")
speak("Hello Piyush, I am Jarvis. How can I help you?")

while True:

    command = input("Enter Command: ").lower()

    if "open chrome" in command:
        speak("Opening Chrome")
        os.system("open -a 'Google Chrome'")

    elif "open youtube" in command:
        speak("Opening Youtube")
        webbrowser.open("https://youtube.com")

    elif "time" in command:
        current_time = datetime.datetime.now().strftime("%H:%M")
        print(current_time)   # also print to the terminal
        speak("The time is " + current_time)

    elif "exit" in command:
        speak("Good Bye Piyush")
        break

    else:
        speak("I don't understand")