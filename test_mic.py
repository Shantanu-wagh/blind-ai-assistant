import speech_recognition as sr

recognizer = sr.Recognizer()

print("🎤 Testing your microphone...")
print("=" * 40)

# List all available mics
print("\n📋 Available microphones on your PC:")
for i, mic in enumerate(sr.Microphone.list_microphone_names()):
    print(f"  [{i}] {mic}")

print("\n" + "=" * 40)
print("🎙️ Speak something after 'Listening...' appears")
print("=" * 40)

try:
    with sr.Microphone() as source:
        print("\n⏳ Adjusting for background noise... (stay quiet for 2 sec)")
        recognizer.adjust_for_ambient_noise(source, duration=2)
        print("✅ Done adjusting\n")

        print("🎤 Listening... SAY SOMETHING NOW!")
        audio = recognizer.listen(source, timeout=7, phrase_time_limit=5)

        print("⏳ Recognizing...")
        text = recognizer.recognize_google(audio, language="en-IN")
        print(f"\n✅ You said: '{text}'")
        print("\n🟢 Microphone is working perfectly!")

except sr.WaitTimeoutError:
    print("\n❌ No sound detected — mic may not be picking up audio")
    print("👉 Check if correct mic is set as default in Windows Sound Settings")

except sr.UnknownValueError:
    print("\n⚠️ Mic heard something but couldn't understand it")
    print("👉 Speak louder and clearer, or reduce background noise")

except sr.RequestError as e:
    print(f"\n❌ Internet error — Google Speech needs internet: {e}")

except Exception as e:
    print(f"\n❌ Error: {e}")

print("\n" + "=" * 40)
input("Press Enter to exit...")