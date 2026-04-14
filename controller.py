import os
import subprocess
import pyautogui
import pyperclip
import webbrowser
from datetime import datetime
from voice import speak

# ✅ APP PATHS
APP_PATHS = {
    "word":                 r"C:\Program Files\Microsoft Office\root\Office16\WINWORD.EXE",
    "excel":                r"C:\Program Files\Microsoft Office\root\Office16\EXCEL.EXE",
    "powerpoint":           r"C:\Program Files\Microsoft Office\root\Office16\POWERPNT.EXE",
    "outlook":              r"C:\Program Files\Microsoft Office\root\Office16\OUTLOOK.EXE",
    "onenote":              r"C:\Program Files\Microsoft Office\root\Office16\ONENOTE.EXE",
    "access":               r"C:\Program Files\Microsoft Office\root\Office16\MSACCESS.EXE",
    "notepad":              "notepad.exe",
    "calculator":           "calc.exe",
    "paint":                "mspaint.exe",
    "cmd":                  "cmd.exe",
    "powershell":           "powershell.exe",
    "file explorer":        "explorer.exe",
    "task manager":         "taskmgr.exe",
    "control panel":        "control.exe",
    "settings":             "ms-settings:",
    "snipping tool":        "SnippingTool.exe",
    "wordpad":              "wordpad.exe",
    "sticky notes":         "StikyNot.exe",
    "chrome":               r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    "firefox":              r"C:\Program Files\Mozilla Firefox\firefox.exe",
    "edge":                 r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
    "brave":                r"C:\Program Files\BraveSoftware\Brave-Browser\Application\brave.exe",
    "vlc":                  r"C:\Program Files\VideoLAN\VLC\vlc.exe",
    "spotify":              r"C:\Users\%USERNAME%\AppData\Roaming\Spotify\Spotify.exe",
    "teams":                r"C:\Users\%USERNAME%\AppData\Local\Microsoft\Teams\current\Teams.exe",
    "zoom":                 r"C:\Users\%USERNAME%\AppData\Roaming\Zoom\bin\Zoom.exe",
    "discord":              r"C:\Users\%USERNAME%\AppData\Local\Discord\app-1.0.9016\Discord.exe",
    "whatsapp":             r"C:\Users\%USERNAME%\AppData\Local\WhatsApp\WhatsApp.exe",
    "telegram":             r"C:\Users\%USERNAME%\AppData\Roaming\Telegram Desktop\Telegram.exe",
    "skype":                r"C:\Program Files (x86)\Microsoft\Skype for Desktop\Skype.exe",
    "vs code":              r"C:\Users\%USERNAME%\AppData\Local\Programs\Microsoft VS Code\Code.exe",
    "vscode":               r"C:\Users\%USERNAME%\AppData\Local\Programs\Microsoft VS Code\Code.exe",
    "visual studio code":   r"C:\Users\%USERNAME%\AppData\Local\Programs\Microsoft VS Code\Code.exe",
    "git bash":             r"C:\Program Files\Git\git-bash.exe",
    "pycharm":              r"C:\Program Files\JetBrains\PyCharm Community Edition\bin\pycharm64.exe",
    "obs":                  r"C:\Program Files\obs-studio\bin\64bit\obs64.exe",
    "steam":                r"C:\Program Files (x86)\Steam\steam.exe",
}

# ✅ EXE NAMES FOR CLOSING
APP_EXE = {
    "word":             "WINWORD.EXE",
    "excel":            "EXCEL.EXE",
    "powerpoint":       "POWERPNT.EXE",
    "outlook":          "OUTLOOK.EXE",
    "onenote":          "ONENOTE.EXE",
    "access":           "MSACCESS.EXE",
    "notepad":          "notepad.exe",
    "calculator":       "calc.exe",
    "paint":            "mspaint.exe",
    "cmd":              "cmd.exe",
    "powershell":       "powershell.exe",
    "file explorer":    "explorer.exe",
    "task manager":     "taskmgr.exe",
    "wordpad":          "wordpad.exe",
    "sticky notes":     "StikyNot.exe",
    "snipping tool":    "SnippingTool.exe",
    "chrome":           "chrome.exe",
    "firefox":          "firefox.exe",
    "edge":             "msedge.exe",
    "brave":            "brave.exe",
    "vlc":              "vlc.exe",
    "spotify":          "Spotify.exe",
    "teams":            "Teams.exe",
    "zoom":             "Zoom.exe",
    "discord":          "Discord.exe",
    "whatsapp":         "WhatsApp.exe",
    "telegram":         "Telegram.exe",
    "skype":            "Skype.exe",
    "vs code":          "Code.exe",
    "vscode":           "Code.exe",
    "visual studio code": "Code.exe",
    "pycharm":          "pycharm64.exe",
    "obs":              "obs64.exe",
    "steam":            "steam.exe",
}

# ✅ ALIASES
ALIASES = {
    "ms word":              "word",
    "microsoft word":       "word",
    "ms excel":             "excel",
    "microsoft excel":      "excel",
    "ms powerpoint":        "powerpoint",
    "microsoft powerpoint": "powerpoint",
    "ppt":                  "powerpoint",
    "slides":               "powerpoint",
    "ms outlook":           "outlook",
    "microsoft outlook":    "outlook",
    "google chrome":        "chrome",
    "mozilla firefox":      "firefox",
    "microsoft edge":       "edge",
    "explorer":             "file explorer",
    "my computer":          "file explorer",
    "files":                "file explorer",
    "terminal":             "cmd",
    "command prompt":       "cmd",
    "visual studio":        "vs code",
    "code":                 "vs code",
}

# ✅ KNOWN WEBSITES
KNOWN_WEBSITES = {
    "amazon":           "https://www.amazon.in",
    "youtube":          "https://www.youtube.com",
    "google":           "https://www.google.com",
    "facebook":         "https://www.facebook.com",
    "instagram":        "https://www.instagram.com",
    "twitter":          "https://www.twitter.com",
    "x":                "https://www.x.com",
    "github":           "https://www.github.com",
    "netflix":          "https://www.netflix.com",
    "flipkart":         "https://www.flipkart.com",
    "linkedin":         "https://www.linkedin.com",
    "reddit":           "https://www.reddit.com",
    "wikipedia":        "https://www.wikipedia.org",
    "gmail":            "https://mail.google.com",
    "whatsapp web":     "https://web.whatsapp.com",
    "chatgpt":          "https://chat.openai.com",
    "maps":             "https://maps.google.com",
    "google maps":      "https://maps.google.com",
    "hotstar":          "https://www.hotstar.com",
    "primevideo":       "https://www.primevideo.com",
    "prime video":      "https://www.primevideo.com",
    "spotify":          "https://open.spotify.com",
    "stackoverflow":    "https://stackoverflow.com",
    "udemy":            "https://www.udemy.com",
    "coursera":         "https://www.coursera.org",
    "swiggy":           "https://www.swiggy.com",
    "zomato":           "https://www.zomato.com",
    "paytm":            "https://www.paytm.com",
    "myntra":           "https://www.myntra.com",
    "meesho":           "https://www.meesho.com",
    "irctc":            "https://www.irctc.co.in",
    "makemytrip":       "https://www.makemytrip.com",
}

# ✅ SITE SEARCH URL TEMPLATES
# How to search on each website
SITE_SEARCH_URLS = {
    "youtube":      "https://www.youtube.com/results?search_query={query}",
    "amazon":       "https://www.amazon.in/s?k={query}",
    "flipkart":     "https://www.flipkart.com/search?q={query}",
    "netflix":      "https://www.netflix.com/search?q={query}",
    "instagram":    "https://www.instagram.com/explore/tags/{query}",
    "twitter":      "https://twitter.com/search?q={query}",
    "x":            "https://x.com/search?q={query}",
    "reddit":       "https://www.reddit.com/search/?q={query}",
    "github":       "https://github.com/search?q={query}",
    "wikipedia":    "https://en.wikipedia.org/wiki/Special:Search?search={query}",
    "google":       "https://www.google.com/search?q={query}",
    "bing":         "https://www.bing.com/search?q={query}",
    "swiggy":       "https://www.swiggy.com/search?query={query}",
    "zomato":       "https://www.zomato.com/search?q={query}",
    "myntra":       "https://www.myntra.com/{query}",
    "meesho":       "https://www.meesho.com/search?q={query}",
    "udemy":        "https://www.udemy.com/courses/search/?q={query}",
    "coursera":     "https://www.coursera.org/search?query={query}",
    "stackoverflow":"https://stackoverflow.com/search?q={query}",
    "makemytrip":   "https://www.makemytrip.com/flights/",
    "hotstar":      "https://www.hotstar.com/in/search?q={query}",
    "primevideo":   "https://www.primevideo.com/search/?phrase={query}",
    "prime video":  "https://www.primevideo.com/search/?phrase={query}",
    "linkedin":     "https://www.linkedin.com/search/results/all/?keywords={query}",
}


def resolve_app(name):
    name = name.lower().strip()
    if name in APP_PATHS:
        return name
    if name in ALIASES:
        return ALIASES[name]
    for key in APP_PATHS:
        if name in key or key in name:
            return key
    for alias, target in ALIASES.items():
        if name in alias or alias in name:
            return target
    return None


def open_app(app_name):
    resolved = resolve_app(app_name)
    if not resolved:
        speak(f"Sorry, I don't know how to open {app_name}")
        return
    path = os.path.expandvars(APP_PATHS[resolved])
    try:
        if path.startswith("ms-settings:"):
            os.system(f"start {path}")
        else:
            subprocess.Popen(path)
        speak(f"Opening {resolved}")
        print(f"✅ Opened: {resolved}")
    except FileNotFoundError:
        speak(f"{resolved} is not installed on this PC")
    except Exception as e:
        speak(f"Could not open {resolved}")
        print(f"❌ Error: {e}")


def close_app(app_name):
    resolved = resolve_app(app_name)
    if not resolved or resolved not in APP_EXE:
        speak(f"Sorry, I don't know how to close {app_name}")
        return
    exe = APP_EXE[resolved]
    result = os.system(f"taskkill /f /im {exe} >nul 2>&1")
    if result == 0:
        speak(f"Closed {resolved}")
    else:
        speak(f"{resolved} is not running")


def open_website(url, name):
    if not url:
        key = name.lower().strip()
        url = KNOWN_WEBSITES.get(key)
        if not url:
            for site, link in KNOWN_WEBSITES.items():
                if key in site or site in key:
                    url = link
                    name = site
                    break
        if not url:
            url = f"https://www.{name.lower().strip()}.com"
    try:
        webbrowser.open(url)
        speak(f"Opening {name}")
        print(f"✅ Opened website: {name} → {url}")
    except Exception as e:
        speak(f"Could not open {name}")
        print(f"❌ Error: {e}")


def search_on_site(site, query):
    """Search a specific website for a query."""
    site = site.lower().strip()
    query_encoded = query.replace(" ", "+")

    # ✅ Find search URL template
    search_url = None
    if site in SITE_SEARCH_URLS:
        search_url = SITE_SEARCH_URLS[site].format(query=query_encoded)
    else:
        # Partial match — "you" matches "youtube"
        for key in SITE_SEARCH_URLS:
            if site in key or key in site:
                search_url = SITE_SEARCH_URLS[key].format(query=query_encoded)
                site = key
                break

    if not search_url:
        # Fallback — Google search scoped to that site
        search_url = f"https://www.google.com/search?q={query_encoded}+site:{site}.com"

    try:
        webbrowser.open(search_url)
        speak(f"Searching {query} on {site}")
        print(f"✅ Site search: {query} on {site} → {search_url}")
    except Exception as e:
        speak(f"Could not search on {site}")
        print(f"❌ Error: {e}")


def execute(intent):
    action = intent.get("action")
    params = intent.get("parameters", {})
    if not params:
        params = intent

    try:

        # ================= OPEN APP =================
        if action == "open_app":
            app = (params.get("app") or intent.get("app", "")).lower().strip()
            open_app(app)

        # ================= CLOSE APP =================
        elif action == "close_app":
            app = (params.get("app") or intent.get("app", "")).lower().strip()
            close_app(app)

        # ================= OPEN WEBSITE =================
        elif action == "open_website":
            url = params.get("url") or intent.get("url", "")
            name = params.get("name") or intent.get("name", url)
            open_website(url, name)

        # ================= SEARCH WEB (Google) =================
        elif action == "search_web":
            query = params.get("query") or intent.get("query", "")
            webbrowser.open(f"https://www.google.com/search?q={query.replace(' ', '+')}")
            speak(f"Searching {query} on Google")

        # ================= SEARCH ON SITE =================
        elif action == "search_on_site":
            site = params.get("site") or intent.get("site", "")
            query = params.get("query") or intent.get("query", "")
            search_on_site(site, query)

        # ================= TYPE =================
        elif action == "type_text":
            text = params.get("text") or intent.get("text", "")
            pyautogui.write(text, interval=0.05)
            speak("Typing")

        # ================= SELECT =================
        elif action == "select_text":
            pyautogui.hotkey("ctrl", "a")
            speak("Selected all text")

        # ================= COPY =================
        elif action == "copy_text":
            pyautogui.hotkey("ctrl", "c")
            speak("Copied")

        # ================= PASTE =================
        elif action == "paste_text":
            pyautogui.hotkey("ctrl", "v")
            speak("Pasted")

        # ================= READ =================
        elif action == "read_text":
            pyautogui.hotkey("ctrl", "c")
            import time
            time.sleep(0.3)
            text = pyperclip.paste()
            if text:
                speak(text[:300])
                return text
            else:
                speak("No text found to read")

        # ================= TIME =================
        elif action == "get_time":
            now = datetime.now().strftime("%I:%M %p")
            speak(f"The time is {now}")

        # ================= UNKNOWN =================
        else:
            speak("Sorry, I did not understand that command")

    except Exception as e:
        print("ERROR:", e)
        speak("Something went wrong")