import webbrowser
from urllib.parse import quote_plus


def search_google(query):
    url = f"https://www.google.com/search?q={quote_plus(query)}"
    webbrowser.open(url)


def open_youtube():
    webbrowser.open("https://www.youtube.com")


def search_youtube(query):
    url = f"https://www.youtube.com/results?search_query={quote_plus(query)}"
    webbrowser.open(url)