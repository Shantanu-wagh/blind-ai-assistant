import json
import re
from openai import OpenAI
from config import OPENAI_API_KEY

client = OpenAI(api_key=OPENAI_API_KEY)

conversation_history = [
    {"role": "system", "content": "You are Aura, a smart AI assistant like Jarvis."}
]

def clean_json(text):
    text = re.sub(r"```json|```", "", text)
    return text.strip()

def get_intent(command):

    prompt = f"""
Convert the user command into JSON. ONLY return JSON, nothing else.

Actions available:
- open_app         → opens a desktop application
- close_app        → closes a desktop application
- open_website     → opens a website directly in browser
- search_web       → searches Google for something
- search_on_site   → searches a specific website (youtube, amazon, flipkart etc)
- select_text
- copy_text
- paste_text
- type_text
- read_text
- get_time

Examples:
"open notepad"                              → {{"action": "open_app", "app": "notepad"}}
"close chrome"                              → {{"action": "close_app", "app": "chrome"}}
"open amazon"                               → {{"action": "open_website", "url": "https://www.amazon.in", "name": "Amazon"}}
"open youtube"                              → {{"action": "open_website", "url": "https://www.youtube.com", "name": "YouTube"}}
"search python tutorials"                   → {{"action": "search_web", "query": "python tutorials"}}
"search python on youtube"                  → {{"action": "search_on_site", "site": "youtube", "query": "python"}}
"search abcd on youtube"                    → {{"action": "search_on_site", "site": "youtube", "query": "abcd"}}
"search iphone on amazon"                   → {{"action": "search_on_site", "site": "amazon", "query": "iphone"}}
"search shoes on flipkart"                  → {{"action": "search_on_site", "site": "flipkart", "query": "shoes"}}
"search batman on netflix"                  → {{"action": "search_on_site", "site": "netflix", "query": "batman"}}
"search ronaldo on instagram"               → {{"action": "search_on_site", "site": "instagram", "query": "ronaldo"}}
"find javascript tutorial on youtube"       → {{"action": "search_on_site", "site": "youtube", "query": "javascript tutorial"}}
"look up samsung phone on amazon"           → {{"action": "search_on_site", "site": "amazon", "query": "samsung phone"}}
"what time is it"                           → {{"action": "get_time"}}
"type hello world"                          → {{"action": "type_text", "text": "hello world"}}

Important rules:
- If user says a website name like amazon, youtube, flipkart → use open_website
- If user says "search X" with no site mentioned → use search_web (Google)
- If user says "search X on SITE" or "search X in SITE" → use search_on_site
- If user says just "search X" where X sounds like a website → use open_website
- Always return valid JSON only

User command: {command}
"""

    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[{"role": "user", "content": prompt}],
            temperature=0
        )

        raw = response.choices[0].message.content
        print("RAW LLM:", raw)

        cleaned = clean_json(raw)
        intent = json.loads(cleaned)

        print("INTENT:", intent)
        return intent

    except Exception as e:
        print("LLM ERROR:", e)
        return {"action": "unknown", "parameters": {}}


def chat_with_ai(user_input):
    conversation_history.append({
        "role": "user",
        "content": user_input
    })

    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=conversation_history
        )

        reply = response.choices[0].message.content

        conversation_history.append({
            "role": "assistant",
            "content": reply
        })

        return reply

    except Exception as e:
        print("CHAT ERROR:", e)
        return "Sorry, something went wrong."