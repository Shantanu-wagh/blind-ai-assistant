# 🤖 AURA — AI Voice Assistant

A voice-controlled AI desktop assistant built with Python for BTech Final Project.

## Features
- 🎤 Wake word detection ("Hey Aura")
- 🖥️ Open and close desktop apps
- 🌐 Open websites and search on YouTube, Amazon, Flipkart etc.
- 📋 Copy, paste, select, type text
- 🕐 Tell current time
- 🧠 Chat mode powered by GPT-4o-mini

## Tech Stack
- Python
- OpenAI GPT-4o-mini
- Google Speech Recognition
- pyttsx3 (Text to Speech)
- Tkinter (GUI)
- PyAutoGUI

## Setup

### 1. Install dependencies
pip install openai speechrecognition pyttsx3 pyautogui pyperclip pyaudio python-dotenv

### 2. Add your API key
Create a `.env` file:
OPENAI_API_KEY=your_openai_api_key_here

### 3. Run
python ui.py

## Usage
1. Click Start Assistant
2. Say "Hey Aura" to wake up
3. Give voice commands
4. Say "stop" to sleep

## Project Structure
- ui.py — GUI (Tkinter)
- main.py — Core loop
- voice.py — Speech recognition and TTS
- llm_engine.py — OpenAI GPT integration
- controller.py — Execute system commands
- shared.py — Shared state
- config.py — Configuration