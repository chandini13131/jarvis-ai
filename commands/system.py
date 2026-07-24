import pyautogui
import os
from datetime import datetime

def get_current_time():
    now = datetime.now()
    return now.strftime("%I:%M %p")

def get_current_date():
    today = datetime.now()
    return today.strftime("%A, %B %d, %Y")

def take_screenshot():
    folder = "screenshots"

    if not os.path.exists(folder):
        os.makedirs(folder)

    filename = datetime.now().strftime("%Y-%m-%d_%H-%M-%S") + ".png"
    path = os.path.join(folder, filename)

    screenshot = pyautogui.screenshot()
    screenshot.save(path)

    return path