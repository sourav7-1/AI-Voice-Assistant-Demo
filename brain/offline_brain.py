import os
import webbrowser
import datetime

def run_offline_command(text, speak):
    text_lower = text.lower()

    # Special commands that perform actions
    if "open youtube" in text_lower:
        webbrowser.open("https://youtube.com")
        speak("Opening YouTube")
        return True

    elif "open google" in text_lower:
        webbrowser.open("https://google.com")
        speak("Opening Google")
        return True

    elif "time" in text_lower:
        current_time = datetime.datetime.now().strftime("%H:%M")
        speak(f"Current time is {current_time}")
        return True

    elif "open vscode" in text_lower:
        os.system("code")
        speak("Opening VS Code")
        return True

    # Response commands that just speak
    responses = {
        "ki koro": "kichui na ami tomake dekhchii",
        "how are you": "I am fine, thank you. How can I help you?",
        "what are you doing": "I am waiting for your command",
        "what is your name": "My name is Sourav Assistant",
        "who made you": "I was created by Sourav",
        "hello": "Hello, how can I help you",
        "hi": "Hi there",
        "thank you": "You are welcome",
        "bye": "Goodbye, have a nice day"
    }

    for key, response in responses.items():
        if key in text_lower:
            speak(response)
            return True

    return False