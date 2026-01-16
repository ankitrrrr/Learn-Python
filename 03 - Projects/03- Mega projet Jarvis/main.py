import speech_recognition as sr
import webbrowser
import pyttsx3
import requests
from openai import OpenAI
from gtts import gTTS
import pygame
import os

# ================= INITIALIZE =================
recognizer = sr.Recognizer()
engine = pyttsx3.init()
pygame.mixer.init()

# ================= API KEYS =================
newsapi = "<YOUR_NEWS_API_KEY>"
client = OpenAI(api_key="<YOUR_OPENAI_API_KEY>")

# ================= SPEAK FUNCTIONS =================
def speak_old(text):
    engine.say(text)
    engine.runAndWait()

def speak(text):
    tts = gTTS(text)
    tts.save("temp.mp3")
    pygame.mixer.music.load("temp.mp3")
    pygame.mixer.music.play()
    while pygame.mixer.music.get_busy():
        pygame.time.Clock().tick(10)
    pygame.mixer.music.unload()
    os.remove("temp.mp3")

# ================= AI PROCESS =================
def aiProcess(command):
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "You are a virtual assistant named Jarvis. Respond concisely like Alexa."},
            {"role": "user", "content": command}
        ]
    )
    return response.choices[0].message.content

# ================= COMMAND PROCESS =================
def processCommand(c):
    c = c.lower().strip()

    if "open google" in c:
        webbrowser.open("https://google.com")
        speak_old("Opening Google through Jarvis made by Ankit.")

    elif "open facebook" in c:
        webbrowser.open("https://facebook.com")
        speak_old("Opening Facebook through Jarvis made by Ankit.")

    elif "open instagram" in c:
        webbrowser.open("https://instagram.com")
        speak_old("Opening Instagram through Jarvis made by Ankit.")

    elif "open youtube" in c:
        webbrowser.open("https://youtube.com")
        speak_old("Opening YouTube through Jarvis made by Ankit.")

    elif "open linkedin" in c:
        webbrowser.open("https://linkedin.com")
        speak_old("Opening LinkedIn through Jarvis made by Ankit.")

    elif "open chatgpt" in c:
        webbrowser.open("https://chatgpt.com")
        speak_old("Opening ChatGPT through Jarvis made by Ankit.")

    elif "open netflix" in c:
        webbrowser.open("https://www.netflix.com")
        speak_old("Opening Netflix through Jarvis made by Ankit.")

    elif "open flipkart" in c:
        webbrowser.open("https://www.flipkart.com")
        speak_old("Opening Flipkart through Jarvis made by Ankit.")

    elif "open amazon" in c:
        webbrowser.open("https://www.amazon.com")
        speak_old("Opening Amazon through Jarvis made by Ankit.")

    elif "open notepad" in c:
        os.system("notepad")
        speak_old("Opening Notepad through Jarvis made by Ankit.")

    elif "open word" in c or "open winword" in c:
        os.system("start winword")
        speak_old("Opening Microsoft Word through Jarvis made by Ankit.")

    elif "open excel" in c:
        os.system("start excel")
        speak_old("Opening Microsoft Excel through Jarvis made by Ankit.")

    elif "open vs code" in c or "open visual studio code" in c:
        os.system("code")
        speak_old("Opening Visual Studio Code through Jarvis made by Ankit.")

    elif "open this pc" in c or "open my computer" in c:
        os.system("explorer shell:MyComputerFolder")
        speak_old("Opening This PC through Jarvis made by Ankit.")

    elif c.startswith("play "):
        song = c.replace("play ", "").strip()
        try:
            import musicLibrary
            link = musicLibrary.music.get(song)
            if link:
                webbrowser.open(link)
                speak_old(f"Playing {song}.")
            else:
                speak_old("Song not found in library.")
        except ImportError:
            speak_old("Music library not available.")

    elif "news" in c:
        r = requests.get(
            f"https://newsapi.org/v2/top-headlines?country=in&apiKey={newsapi}"
        )
        if r.status_code == 200:
            articles = r.json().get("articles", [])
            for article in articles[:5]:
                speak(article["title"])
        else:
            speak("Unable to fetch news.")

    elif "exit" in c or "quit" in c:
        speak_old("Goodbye from Jarvis made by Ankit.")
        exit()

    else:
        try:
            output = aiProcess(c)
            speak(output)
        except Exception:
            speak("Sorry, I am facing some technical issue.")

# ================= MAIN LOOP =================
if __name__ == "__main__":
    speak("Jarvis is starting, made by Ankit")

    while True:
        try:
            with sr.Microphone() as source:
                print("Listening for wake word...")
                audio = recognizer.listen(source, timeout=2, phrase_time_limit=1)
                wake_word = recognizer.recognize_google(audio).lower()

            if wake_word == "jarvis":
                speak("Yes Ankit")
                print("Jarvis activated")

                with sr.Microphone() as source:
                    audio = recognizer.listen(source)
                    command = recognizer.recognize_google(audio)
                    print("Command:", command)
                    processCommand(command)

        except sr.WaitTimeoutError:
            pass
        except sr.UnknownValueError:
            print("Could not understand audio")
        except sr.RequestError as e:
            print("Speech service error:", e)
        except Exception as e:
            print("Unexpected error:", e)
