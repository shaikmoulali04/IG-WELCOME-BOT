import os
import time
import json
from instagrapi import Client
from dotenv import load_dotenv

load_dotenv()

IG_USER = os.getenv("IG_USERNAME")
IG_PASS = os.getenv("IG_PASSWORD")
WELCOME_TEXT = os.getenv("WELCOME_TEXT", "Hey! Welcome to the group 🎉✨ Please follow rules & enjoy!")
POLL_INTERVAL = int(os.getenv("POLL_INTERVAL", "10"))
STATE_FILE = "seen_state.json"

KEYWORDS = ["added", "joined", "added you", "added to the chat", "was added"]

def load_state():
    if os.path.exists(STATE_FILE):
        with open(STATE_FILE, "r") as f:
            return json.load(f)
    return {"threads": {}}

def save_state(state):
    with open(STATE_FILE, "w") as f:
        json.dump(state, f)

def main():
    if not IG_USER or not IG_PASS:
        print("Set IG_USERNAME and IG_PASSWORD in env.")
        return

    cl = Client()

    print("Logging in...")
    try:
        cl.login(IG_USER, IG_PASS)
    except Exception as e:
        print("Login failed:", e)
        return

    state = load_state()
    print("Bot started. Polling inbox every", POLL_INTERVAL, "s")

    while True:
        try:
            threads = cl.direct_threads(amount=20)
            for thread in threads:
                thread_id = str(thread.id)
                last_seen = state["threads"].get(thread_id)
                items = getattr(thread, "items", []) or []
                for item in reversed(items):
                    item_id = getattr(item, "id", None) or getattr(item, "item_id", None) or getattr(item, "client_context", None)
                    if item_id is None:
                        continue
                    if last_seen and item_id <= last_seen:
                        continue

                    text = ""
                    if hasattr(item, "text") and item.text:
                        text = item.text.lower()
                    item_type = getattr(item, "item_type", "") or getattr(item, "action", "")
                    item_type = str(item_type).lower()

                    matched = False
                    for kw in KEYWORDS:
                        if kw in text:
                            matched = True
                            break
                    if not matched:
                        if "participant" in item_type or "add" in item_type:
                            matched = True

                    if matched:
                        print(f"[+] Detected add in thread {thread_id} (item {item_id}). Sending welcome...")
                        try:
                            cl.direct_send(text=WELCOME_TEXT, thread_ids=[thread_id])
                            print("  -> welcome sent")
                        except Exception as ex:
                            print("  -> failed to send:", ex)

                    state["threads"][thread_id] = item_id
                time.sleep(0.5)
            save_state(state)
        except Exception as e:
            print("Error while polling:", e)
        time.sleep(POLL_INTERVAL)

if __name__ == "__main__":
    main()
