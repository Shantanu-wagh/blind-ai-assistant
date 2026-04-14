import speech_recognition as sr
import pyttsx3
import threading

recognizer = sr.Recognizer()

WAKE_WORDS = ["hey aura", "aura", "hara", "ora", "ara"]
STOP_WORDS = ["stop", "exit", "terminate"]


def speak(text):
    def run():
        try:
            engine = pyttsx3.init()
            engine.setProperty('rate', 170)
            engine.setProperty('volume', 1.0)
            engine.say(str(text))
            engine.runAndWait()
        except Exception as e:
            print("VOICE ERROR:", e)

    threading.Thread(target=run, daemon=True).start()


def listen():
    try:
        with sr.Microphone() as source:
            print("🎤 [listen] Adjusting noise...")
            recognizer.adjust_for_ambient_noise(source, duration=0.5)
            print("🎤 [listen] Ready — listening for wake word...")

            try:
                audio = recognizer.listen(source, timeout=8, phrase_time_limit=4)
            except sr.WaitTimeoutError:
                print("⏰ [listen] Timeout — no sound")
                return ""

        print("⏳ [listen] Recognizing...")
        text = recognizer.recognize_google(audio, language="en-IN").lower()
        print(f"✅ [listen] Got: '{text}'")
        return text

    except sr.UnknownValueError:
        print("⚠️ [listen] Could not understand audio")
        return ""
    except Exception as e:
        print(f"❌ [listen] Error: {e}")
        return ""


def listen_command():
    try:
        with sr.Microphone() as source:
            print("🎤 [command] Adjusting noise...")
            recognizer.adjust_for_ambient_noise(source, duration=0.5)
            print("🎤 [command] Ready — listening for command...")

            try:
                audio = recognizer.listen(source, timeout=8, phrase_time_limit=6)
            except sr.WaitTimeoutError:
                print("⏰ [command] Timeout — no sound")
                return ""

        print("⏳ [command] Recognizing...")
        command = recognizer.recognize_google(audio, language="en-IN").lower()
        print(f"✅ [command] Got: '{command}'")
        return command

    except sr.UnknownValueError:
        print("⚠️ [command] Could not understand audio")
        return ""
    except Exception as e:
        print(f"❌ [command] Error: {e}")
        return ""