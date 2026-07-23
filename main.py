from voice.speech_to_text import get_command
from voice.text_to_speech import speak
from commands.browser import search_google
from commands.system import get_current_time
from commands.browser import (
    search_google,
    open_youtube,
    search_youtube,
)

text = get_command().lower()
text = text.strip().replace(".", "")

print("Detected:", text)

if "open chrome" in text:
    speak("Opening Chrome.")
    open_chrome()

elif "calculator" in text:
    speak("Opening Calculator.")
    open_calculator()

elif "notepad" in text:
    speak("Opening Notepad.")
    open_notepad()

elif "file explorer" in text:
    speak("Opening File Explorer.")
    open_file_explorer()

elif "visual studio code" in text or "vscode" in text:
    speak("Opening Visual Studio Code.")
    open_vscode()

elif "search google for" in text:
    query = text.replace("search google for", "").strip()

    if query:
        speak(f"Searching Google for {query}.")
        search_google(query)
    else:
        speak("What would you like me to search for?")
elif "open youtube" in text:
    speak("Opening YouTube.")
    open_youtube()

elif "search youtube for" in text:
    query = text.replace("search youtube for", "").strip()

    if query:
        speak(f"Searching YouTube for {query}.")
        search_youtube(query)
    else:
        speak("What would you like me to search on YouTube?")
elif "time" in text:
    current_time = get_current_time()
    speak(f"The current time is {current_time}.")

else:
    speak("Sorry, I don't know that command.")