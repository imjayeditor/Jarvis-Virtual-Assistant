import speech_recognition as sr
import pyttsx3
import webbrowser
import subprocess
import datetime
import os
import pyautogui
import urllib.parse
import time


# =========================
# JARVIS SETUP
# =========================

recognizer = sr.Recognizer()

engine = pyttsx3.init()

# Voice settings
voices = engine.getProperty("voices")

if len(voices) > 0:
    engine.setProperty("voice", voices[0].id)

engine.setProperty("rate", 170)
engine.setProperty("volume", 1.0)


# =========================
# SPEAK FUNCTION
# =========================

def speak(text):
    print("JARVIS:", text)

    engine.say(text)
    engine.runAndWait()


# =========================
# LISTEN FUNCTION
# =========================

def listen():
    with sr.Microphone() as source:

        print("\nListening...")

        recognizer.adjust_for_ambient_noise(source, duration=0.5)

        try:
            audio = recognizer.listen(
                source,
                timeout=5,
                phrase_time_limit=8
            )

        except sr.WaitTimeoutError:
            print("No voice detected.")
            return ""

    try:

        print("Recognizing...")

        command = recognizer.recognize_google(
            audio,
            language="en-IN"
        )

        command = command.lower()

        print("YOU:", command)

        return command

    except sr.UnknownValueError:

        speak("Sorry sir, I could not understand.")

        return ""

    except sr.RequestError:

        speak("Sorry sir, speech recognition service is not available.")

        return ""


# =========================
# OPEN WEBSITE
# =========================

def open_website(url, name):

    speak("Opening " + name)

    webbrowser.open(url)


# =========================
# GOOGLE SEARCH
# =========================

def google_search(command):

    search_text = command

    words_to_remove = [
        "search google for",
        "search for",
        "google search",
        "search"
    ]

    for word in words_to_remove:

        if search_text.startswith(word):

            search_text = search_text.replace(
                word,
                "",
                1
            ).strip()

            break

    if search_text:

        speak("Searching Google for " + search_text)

        url = (
            "https://www.google.com/search?q="
            + urllib.parse.quote(search_text)
        )

        webbrowser.open(url)

    else:

        speak("What should I search for?")


# =========================
# YOUTUBE SEARCH
# =========================

def youtube_search(command):

    search_text = command

    words_to_remove = [
        "search youtube for",
        "youtube search",
        "play",
        "search youtube"
    ]

    for word in words_to_remove:

        if search_text.startswith(word):

            search_text = search_text.replace(
                word,
                "",
                1
            ).strip()

            break

    if search_text:

        speak("Searching YouTube for " + search_text)

        url = (
            "https://www.youtube.com/results?search_query="
            + urllib.parse.quote(search_text)
        )

        webbrowser.open(url)

    else:

        open_website(
            "https://www.youtube.com",
            "YouTube"
        )


# =========================
# OPEN APPLICATION
# =========================

def open_application(command):

    if "notepad" in command:

        speak("Opening Notepad")

        subprocess.Popen("notepad.exe")


    elif "calculator" in command or "calc" in command:

        speak("Opening Calculator")

        subprocess.Popen("calc.exe")


    elif "file explorer" in command or "explorer" in command:

        speak("Opening File Explorer")

        subprocess.Popen("explorer.exe")


    elif "command prompt" in command or "cmd" in command:

        speak("Opening Command Prompt")

        subprocess.Popen("cmd.exe")


    elif "powershell" in command:

        speak("Opening PowerShell")

        subprocess.Popen("powershell.exe")


    elif "vscode" in command or "visual studio code" in command:

        speak("Opening Visual Studio Code")

        subprocess.Popen("code")


# =========================
# TIME
# =========================

def tell_time():

    current_time = datetime.datetime.now().strftime("%I:%M %p")

    speak("Sir, the time is " + current_time)


# =========================
# DATE
# =========================

def tell_date():

    current_date = datetime.datetime.now().strftime(
        "%A, %d %B %Y"
    )

    speak("Today is " + current_date)


# =========================
# COMPUTER COMMANDS
# =========================

def computer_commands(command):

    # Screenshot
    if "screenshot" in command:

        speak("Taking screenshot")

        screenshot = pyautogui.screenshot()

        filename = (
            "jarvis_screenshot_"
            + datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
            + ".png"
        )

        screenshot.save(filename)

        speak("Screenshot saved")


    # Minimize
    elif "minimize window" in command:

        speak("Minimizing window")

        pyautogui.hotkey("win", "down")


    # Show desktop
    elif "show desktop" in command:

        speak("Showing desktop")

        pyautogui.hotkey("win", "d")


    # Lock computer
    elif "lock computer" in command:

        speak("Locking computer")

        os.system("rundll32.exe user32.dll,LockWorkStation")


# =========================
# MAIN COMMAND PROCESSOR
# =========================

def execute_command(command):

    if not command:
        return True


    # -------------------------
    # EXIT
    # -------------------------

    if (
        "exit" in command
        or "quit" in command
        or "stop jarvis" in command
        or "goodbye" in command
    ):

        speak("Goodbye sir. Have a nice day.")

        return False


    # -------------------------
    # GREETING
    # -------------------------

    if (
        "hello jarvis" in command
        or "hi jarvis" in command
        or "hey jarvis" in command
    ):

        speak("Hello sir. How can I help you?")

        return True


    # -------------------------
    # HOW ARE YOU
    # -------------------------

    if "how are you" in command:

        speak("I am absolutely fine sir. Ready to help you.")

        return True


    # -------------------------
    # TIME
    # -------------------------

    if "time" in command:

        tell_time()

        return True


    # -------------------------
    # DATE
    # -------------------------

    if "date" in command or "today" in command:

        tell_date()

        return True


    # -------------------------
    # GOOGLE
    # -------------------------

    if (
        "open google" in command
        and "search" not in command
    ):

        open_website(
            "https://www.google.com",
            "Google"
        )

        return True


    # -------------------------
    # YOUTUBE
    # -------------------------

    if (
        "open youtube" in command
        and "search" not in command
        and "play" not in command
    ):

        open_website(
            "https://www.youtube.com",
            "YouTube"
        )

        return True


    # -------------------------
    # GMAIL
    # -------------------------

    if "open gmail" in command:

        open_website(
            "https://mail.google.com",
            "Gmail"
        )

        return True


    # -------------------------
    # INSTAGRAM
    # -------------------------

    if "open instagram" in command:

        open_website(
            "https://www.instagram.com",
            "Instagram"
        )

        return True


    # -------------------------
    # FACEBOOK
    # -------------------------

    if "open facebook" in command:

        open_website(
            "https://www.facebook.com",
            "Facebook"
        )

        return True


    # -------------------------
    # GOOGLE SEARCH
    # -------------------------

    if (
        "search google" in command
        or "search for" in command
        or command.startswith("search ")
    ):

        google_search(command)

        return True


    # -------------------------
    # YOUTUBE SEARCH
    # -------------------------

    if (
        "search youtube" in command
        or command.startswith("play ")
    ):

        youtube_search(command)

        return True


    # -------------------------
    # APPLICATIONS
    # -------------------------

    if any(
        word in command
        for word in [
            "open notepad",
            "open calculator",
            "open calc",
            "open file explorer",
            "open explorer",
            "open command prompt",
            "open cmd",
            "open powershell",
            "open vscode",
            "open visual studio code"
        ]
    ):

        open_application(command)

        return True


    # -------------------------
    # COMPUTER COMMANDS
    # -------------------------

    if (
        "screenshot" in command
        or "minimize window" in command
        or "show desktop" in command
        or "lock computer" in command
    ):

        computer_commands(command)

        return True


    # -------------------------
    # WEBSITE BY NAME
    # -------------------------

    if "open wikipedia" in command:

        open_website(
            "https://www.wikipedia.org",
            "Wikipedia"
        )

        return True


    if "open github" in command:

        open_website(
            "https://github.com",
            "GitHub"
        )

        return True


    if "open chatgpt" in command:

        open_website(
            "https://chatgpt.com",
            "ChatGPT"
        )

        return True


    # -------------------------
    # UNKNOWN COMMAND
    # -------------------------

    speak("I am not understand.")
    speak("Please say that again.")

    return True


# =========================
# START JARVIS
# =========================

if __name__ == "__main__":

    speak("Hello sir. I am Jarvis.")

    speak("Voice system is online.")

    speak("How may I help you?")

    running = True

    while running:

        command = listen()

        running = execute_command(command)

        time.sleep(0.5)
