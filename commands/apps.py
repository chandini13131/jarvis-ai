import os
import webbrowser


def open_chrome():
    print("Opening Chrome...")
    webbrowser.open("https://www.google.com")


def open_calculator():
    print("Opening Calculator...")
    os.system("calc")


def open_notepad():
    print("Opening Notepad...")
    os.system("notepad")


def open_file_explorer():
    print("Opening File Explorer...")
    os.system("explorer")


def open_vscode():
    print("Opening VS Code...")
    os.system("code")