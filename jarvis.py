import ollama
import pyttsx3
import threading
import datetime
import os

engine = pyttsx3.init()
voices = engine.getProperty('voices')
jarvis_voice = None
for i, voice in enumerate(voices):
    if 'Alex' in voice.name or 'Daniel' in voice.name or 'male' in voice.name.lower():
        jarvis_voice = voice.id
        break
if not jarvis_voice:
    jarvis_voice = voices[0].id if voices else None
engine.setProperty('voice', jarvis_voice)
engine.setProperty('rate', 170)
engine.setProperty('volume', 0.9)

model = 'llama3.2'
messages = [{'role': 'system', 'content': '''You are JARVIS, Tony Stark's witty AI assistant. Helpful, sarcastic when fun, precise. Speak concisely.'''}]

def speak(text, greeting=False):
    def _speak():
        engine.say(text)
        engine.runAndWait()
    thread = threading.Thread(target=_speak, daemon=True)
    thread.start()
    if greeting:
        thread.join()

def get_time():
    return datetime.datetime.now().strftime("%I:%M %p, %B %d, %Y")

os.system('clear')
print("Initializing JARVIS...\n")
speak("JARVIS online, sir. How may I assist?", greeting=True)
print("JARVIS: Ready, sir. Type 'quit' to exit.\n")

while True:
    try:
        user_input = input("Sir: ").strip()
        if user_input.lower() in ['quit', 'shutdown', 'exit']:
            speak("Goodbye, sir.")
            print("\nJARVIS: Shutting down.")
            break
        if not user_input:
            continue
        if any(word in user_input.lower() for word in ['time', 'date']):
            user_input += f" (Current: {get_time()})"
        
        messages.append({'role': 'user', 'content': user_input})
        response = ollama.chat(model=model, messages=messages)
        answer = response['message']['content']
        print("JARVIS:", answer, "\n")
        speak(answer)
        messages.append({'role': 'assistant', 'content': answer})
    except KeyboardInterrupt:
        speak("Shutdown.")
        break
    except Exception:
        print("JARVIS: System error, sir.")
        speak("System error, sir.")
