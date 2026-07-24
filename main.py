from voice.speech_to_text import get_command
from voice.text_to_speech import speak
from commands.browser import search_google
from commands.system import get_current_time
from commands.system import get_current_time, get_current_date
from commands.system import (
    get_current_time,
    get_current_date,
    take_screenshot,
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

elif "date" in text or "today" in text:
    today = get_current_date()
    speak(f"Today is {today}.")

elif "take screenshot" in text or "take a screenshot" in text:
    speak("Taking screenshot.")
    path = take_screenshot()
    speak("Screenshot saved successfully.")
    print("Saved at:", path)

else:
    speak("Sorry, I don't know that command.")