import speech_recognition as sr
import pyttsx3
import pywhatkit
import webbrowser
import time

# -------------------------------
# VOICE ENGINE (LOUD)
# -------------------------------
engine = pyttsx3.init()
voices = engine.getProperty("voices")
engine.setProperty("voice", voices[1].id)  # Female voice
engine.setProperty("rate", 170)            # Speaking speed
engine.setProperty("volume", 1.0)          # MAX VOLUME


def speak(text):
    engine.say(text)
    engine.runAndWait()
    print(f"Assistant: {text}")


# -------------------------------
# LISTEN FUNCTION
# -------------------------------
def listen():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        audio = r.listen(source)

    try:
        command = r.recognize_google(audio)
        command = command.lower()
        print("You said:", command)
        return command
    except:
        speak("Sorry, I did not hear you. Say again.")
        return ""


# -------------------------------
# CONTACTS (YOUR NUMBERS)
# -------------------------------
whatsapp_contacts = {
    "zeeni": "+923452414533",
    "mubeen": "+923196457303",
    "ami jan": "+923025067078",
    "ayesha": "+923066167947"
}

call_contacts = {
    "amin jan": "+923025067078",
    "zarmeen": "+923087307761"
}

quick_messages = ["hello", "ok", "bye", "yes", "no", "fine", "let's go"]


# -------------------------------
# WHATSAPP SEND MESSAGE
# -------------------------------
def send_whatsapp_message(name, message):
    if name not in whatsapp_contacts:
        speak("I don't have this contact saved.")
        return

    number = whatsapp_contacts[name]
    speak(f"Sending message to {name}")
    pywhatkit.sendwhatmsg_instantly(number, message)
    speak("Message sent.")


# -------------------------------
# WHATSAPP CALL
# -------------------------------
def whatsapp_call(name):
    if name not in call_contacts:
        speak("This number is not saved for calling.")
        return

    number = call_contacts[name]
    webbrowser.open(f"https://wa.me/{number}")
    speak(f"Calling {name}")
    time.sleep(4)


# -------------------------------
# BRAIN
# -------------------------------
def process(command):
    # ---- PLAY YOUTUBE ----
    if "play" in command:
        song = command.replace("play", "")
        speak(f"Playing {song} on YouTube")
        pywhatkit.playonyt(song)
        return

    # ---- OPEN APPS ----
    if "open google" in command:
        speak("Opening Google")
        webbrowser.open("https://google.com")
        return

    if "open youtube" in command:
        speak("Opening YouTube")
        webbrowser.open("https://youtube.com")
        return

    if "open instagram" in command:
        speak("Opening Instagram")
        webbrowser.open("https://instagram.com")
        return

    if "open snapchat" in command:
        speak("Opening Snapchat")
        webbrowser.open("https://snapchat.com")
        return

    if "open tiktok" in command:
        speak("Opening TikTok")
        webbrowser.open("https://tiktok.com")
        return

    if "open whatsapp" in command:
        speak("Opening WhatsApp")
        webbrowser.open("https://web.whatsapp.com")
        return

    # ---- QUICK WHATSAPP MESSAGE ----
    for msg in quick_messages:
        if msg in command:
            # Example: "send hello to zeeni"
            for name in whatsapp_contacts:
                if name in command:
                    send_whatsapp_message(name, msg)
                    return

    # ---- CUSTOM MESSAGE ----
    if "send message to" in command:
        try:
            name = command.split("send message to")[1].split("saying")[0].strip()
            message = command.split("saying")[1].strip()
            send_whatsapp_message(name, message)
        except:
            speak("Say like: send message to Zeeni saying I am coming.")
        return

    # ---- WHATSAPP CALL ----
    if "call" in command:
        for name in call_contacts:
            if name in command:
                whatsapp_call(name)
                return

    # ---- UNKNOWN COMMAND ----
    speak("I did not understand this.")


# -------------------------------
# MAIN LOOP (NEVER STOPS)
# -------------------------------
speak("Hey, I am Assistant. I am ready.")

while True:
    speak("What you want next?")
    command = listen()
    if "stop assistant" in command:
        speak("Okay, stopping. Goodbye.")
        break

    if command:
        process(command)