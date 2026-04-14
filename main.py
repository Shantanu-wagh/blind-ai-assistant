import time


def main():
    print("🔥 MAIN STARTED")

    from shared import get_ui
    from voice import listen, listen_command, speak, WAKE_WORDS, STOP_WORDS
    from llm_engine import get_intent, chat_with_ai
    from controller import execute

    # ✅ Check UI — should connect immediately now
    ui = None
    for i in range(20):
        ui = get_ui()
        if ui is not None:
            break
        print(f"⏳ Waiting for UI... attempt {i+1}")
        time.sleep(0.2)

    if ui is None:
        print("❌ Could not connect to UI")
        return

    print("✅ UI CONNECTED SUCCESSFULLY")

    speak("Aura is ready. Say Hey Aura to begin.")

    active = False
    chat_mode = False

    while True:
        try:
            ui = get_ui()
            if ui is None:
                time.sleep(0.2)
                continue

            # ================= WAKE MODE =================
            if not active:
                ui.update_status("🎤 Waiting for wake word...")
                ui.update_subtitle("Say: Hey Aura")
                print("👂 Waiting for wake word...")

                text = listen()
                print(f"🔍 Heard: '{text}'")

                if text:
                    ui.update_subtitle(f"Heard: {text}")

                if text and any(word in text for word in WAKE_WORDS):
                    active = True
                    speak("Yes, I am listening")
                    ui.update_status("🎤 Listening...")
                    ui.update_subtitle("Go ahead, give a command!")
                    ui.add_chat("🟢 Aura activated!")

            # ================= ACTIVE MODE =================
            else:
                ui.update_status("🎤 Listening...")
                ui.update_subtitle("Listening for your command...")
                print("👂 Waiting for command...")

                command = listen_command()
                print(f"🔍 Command: '{command}'")

                if not command:
                    ui.update_subtitle("Didn't catch that, try again...")
                    continue

                ui.update_subtitle(f"You: {command}")
                ui.add_chat(f"You: {command}")

                # ================= STOP =================
                if any(word in command for word in STOP_WORDS):
                    speak("Going to sleep")
                    ui.update_status("🎤 Waiting for wake word...")
                    ui.update_subtitle("Say: Hey Aura")
                    ui.add_chat("💤 Aura went to sleep")
                    active = False
                    continue

                # ================= CHAT MODE =================
                if "chat mode" in command:
                    chat_mode = True
                    speak("Entering chat mode")
                    ui.add_chat("AI: Chat mode activated")
                    continue

                if "command mode" in command:
                    chat_mode = False
                    speak("Returning to command mode")
                    ui.add_chat("AI: Command mode activated")
                    continue

                # ================= CHAT =================
                if chat_mode:
                    ui.update_status("🧠 Thinking...")
                    ui.update_subtitle("Processing your question...")
                    reply = chat_with_ai(command)
                    ui.add_chat(f"AI: {reply}")
                    speak(reply[:200])
                    ui.update_status("🎤 Listening...")
                    continue

                # ================= COMMAND =================
                ui.update_status("⚡ Executing...")
                ui.update_subtitle("Running your command...")
                intent = get_intent(command)
                print("Intent:", intent)
                ui.add_chat(f"AI: {intent.get('action', 'processing')}")
                execute(intent)
                ui.update_status("🎤 Listening...")
                ui.update_subtitle("Done! Give another command or say stop.")

        except Exception as e:
            print(f"❌ Error in main loop: {e}")
            time.sleep(1)