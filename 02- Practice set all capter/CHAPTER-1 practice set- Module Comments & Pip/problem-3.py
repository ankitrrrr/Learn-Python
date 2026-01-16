#Install an external module and use it to perform an operation of your interest..
import pyttsx3

# Initialize the engine
engine = pyttsx3.init()

# Set properties (optional)
engine.setProperty('rate', 150)     # Speed of speech (default is ~200)
engine.setProperty('volume', 1.0)   # Volume (0.0 to 1.0)

# Text to speak
text = "Hello! I am Jarvis, your voice assistant."

# Speak the text
engine.say(text)

# Wait until the speaking is finished
engine.runAndWait()
