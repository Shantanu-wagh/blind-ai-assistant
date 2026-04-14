import speech_recognition as sr

recognizer = sr.Recognizer()

WAKE_WORDS = ["hey aura", "aura"]

print("🎤 Wake Word Detection Test")
print("=" * 40)
print("Say 'Hey Aura' clearly after Listening appears...")
print("=" * 40)

while True:
    try:
        with sr.Microphone() as source:
            recognizer.adjust_for_ambient_noise(source, duration=0.5)
            print("\n🎤 Listening... say HEY AURA now!")

            audio = recognizer.listen(source, timeout=7, phrase_time_limit=4)

            print("⏳ Recognizing...")
            text = recognizer.recognize_google(audio, language="en-IN").lower()

            print(f"✅ You said: '{text}'")

            # Check wake word
            detected = any(word in text for word in WAKE_WORDS)

            if detected:
                print("🟢 WAKE WORD DETECTED! App would activate now.")
            else:
                print(f"🔴 Wake word NOT detected in: '{text}'")
                print(f"   It needs to contain one of: {WAKE_WORDS}")
                print("   👉 Try saying it more clearly or closer to mic")

    except sr.WaitTimeoutError:
        print("⏰ Timeout — nothing heard, trying again...")

    except sr.UnknownValueError:
        print("⚠️ Heard something but couldn't understand — speak clearly")

    except KeyboardInterrupt:
        print("\n👋 Test stopped.")
        break

    except Exception as e:
        print(f"❌ Error: {e}")