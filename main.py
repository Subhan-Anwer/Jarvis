from simple_chalk import green, yellow, red
import speech_recognition as sr
import webbrowser
import pyttsx3
import musicLibrary

recognizer = sr.Recognizer()
engine = pyttsx3.init() # Initialize the text-to-speech engine
chrome_path = r"C:/Program Files/Google/Chrome/Application/chrome.exe"
webbrowser.register('chrome', None, webbrowser.BackgroundBrowser(chrome_path))


def speak(text):
    engine.say(text)
    engine.runAndWait()

def processCommand(command):
    if command.lower().startswith("search"):
        search_input = command.lower().replace("search", "").strip()
        search_query = search_input.replace(" ", "+")
        webbrowser.get('chrome').open(f"https://www.google.com/search?q={search_query}")
        
    elif command.lower().startswith("open"):
        search_query = command.lower().replace("open", "").strip()
        webbrowser.get('chrome').open(f"https://www.{search_query}.com")
                
    elif command.lower().startswith("play"):
        song = command.lower().replace("play", "").strip()
        print(song)
        webbrowser.get('chrome').open(musicLibrary.music[song])



if __name__ == "__main__":
    speak("Initializing Jarvis...")
    while True:
        r = sr.Recognizer()
        try:
            with sr.Microphone() as source: # listening from microphone and storing in "audio"
                # print("Listening.")
                # print("Listening..")
                print("Listening...")
                audio = r.listen(source, timeout=2, phrase_time_limit=1)
            
            print(yellow("Recognizing..."))
            word = r.recognize_google(audio) # recognizing user's "audio" and storing in "word"            

            
            if word.lower() == "jarvis":
                speak("Jarvis Activated!")
                print(green("Jarvis Activated!"))
                while True:
                    with sr.Microphone() as source: # listening from microphone and storing in "audio"
                        print("Waiting for Command...")
                        audio = r.listen(source)
                        command = r.recognize_google(audio)
                        if command.lower() in ["exit", "stop", "bye", "by", "goodbye", "deactivate"]:
                            speak("Deactivating Jarvis. Goodbye!")
                            print(red("Deactivating Jarvis. Goodbye!"))
                            break
                        else:
                            processCommand(command)
                
            # speak("Finalizing Jarvis...")
            
        except Exception as e:
            print(red("Sorry, I didn't get that"))
            
    print("Finalizing Jarvis...")