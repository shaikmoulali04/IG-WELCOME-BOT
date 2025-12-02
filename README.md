# Instagram Group Welcome Bot
This bot automatically sends welcome messages in Instagram group chats when a new member is added. 

## Setup

1. Clone or extract this folder.
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Copy `.env.example` to `.env` and set your IG_USERNAME, IG_PASSWORD, and WELCOME_TEXT.
4. Run the bot:
   ```bash
   python ig_welcome_bot.py
   ```

### Notes
- Use a test account first to avoid issues.
- Run on a server (Replit, Railway, VPS) for 24/7 operation.
- Adjust POLL_INTERVAL in `.env` for faster/slower inbox polling.
