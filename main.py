"""Jarvis v0.1 - text-based command loop (automation stage).
Type commands now; speech and an LLM brain get plugged in later.
"""
import datetime
import os
import subprocess
import webbrowser

SITES = {
    "youtube": "https://www.youtube.com",
    "github": "https://github.com",
    "gmail": "https://mail.google.com",
}

APPS = {
    "notepad": "notepad.exe",
    "calculator": "calc.exe",
    "chrome": "chrome",
    "vscode": "code",
}


def speak(text):
    # Swap this for pyttsx3 text-to-speech later.
    print(f"Jarvis: {text}")


def handle(command):
    command = command.lower().strip()

    if command in ("exit", "quit", "bye"):
        speak("Goodbye, sir.")
        return False

    if "time" in command:
        speak(datetime.datetime.now().strftime("It's %I:%M %p."))
    elif command.startswith("open "):
        target = command[5:].strip()
        if target in SITES:
            webbrowser.open(SITES[target])
            speak(f"Opening {target}.")
        elif target in APPS:
            try:
                subprocess.Popen(APPS[target], shell=True)
                speak(f"Opening {target}.")
            except OSError:
                speak(f"I couldn't open {target}.")
        else:
            speak(f"I don't know how to open {target} yet.")
    else:
        speak("I don't understand that yet.")
    return True


def main():
    speak("Jarvis online. How can I help?")
    while True:
        command = input("You: ")
        if not handle(command):
            break


if __name__ == "__main__":
    main()
