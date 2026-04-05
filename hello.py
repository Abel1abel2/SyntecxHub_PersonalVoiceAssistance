import speech_recognition as sr
import pyttsx3
import datetime
import webbrowser
import pyautogui

def respond(text):
    """Re-initializes the engine each time to prevent audio hanging on Windows."""
    print(f"Assistant: {text}")
    try:
        # Initializing inside the function ensures the driver is 'fresh'
        engine = pyttsx3.init()
        engine.setProperty('rate', 180)
        engine.say(text)
        engine.runAndWait()
        # Strictly stop and delete to free up the system sound
        engine.stop()
        del engine 
    except Exception as e:
        print(f"Speech Error: {e}")

def get_time():
    return f"The current time is {datetime.datetime.now().strftime('%I:%M %p')}"

def open_app(command):
    if "chrome" in command:
        webbrowser.open("http://www.google.com")
        return "Opening Google Chrome."
    return "Application not found."

# Mapping Dictionary
COMMAND_MAP = {
    "time": lambda cmd: get_time(),
    "open": lambda cmd: open_app(cmd),
    "hello": lambda cmd: "Hi there!",
}

def listen_for_command():
    recognizer = sr.Recognizer()
    try:
        with sr.Microphone() as source:
            recognizer.adjust_for_ambient_noise(source, duration=1)
            print("\n[Listening...]")
            # Shortened timeout to keep the loop snappy
            audio = recognizer.listen(source, timeout=5, phrase_time_limit=5)
            query = recognizer.recognize_google(audio)
            print(f"User: {query}")
            return query.lower()
    except Exception:
        # This catches the 'for a in result' error and just restarts the loop
        return None

def main():
    # Initial Greeting
    respond("System online. How can I help you?")
    
    while True:
        command = listen_for_command()
        
        if not command:
            continue

        if "stop" in command or "exit" in command:
            respond("Goodbye!")
            break

        processed = False
        for key, action in COMMAND_MAP.items():
            if key in command:
                response_text = action(command)
                respond(response_text)
                processed = True
                break
        
        if not processed:
            # Added a voice response here so you know it heard you
            respond("I heard you, but I don't have a rule for that.")

if __name__ == "__main__":
    main()