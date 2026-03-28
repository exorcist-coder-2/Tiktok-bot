# TikTok Video Bot Setup Guide

## Step 1: Create a Telegram Bot

1. Open Telegram and search for **@BotFather**
2. Click on it and type `/start`
3. Type `/newbot`
4. Give your bot a name (e.g., "TikTok Video Bot")
5. Give it a username (e.g., "tiktok_video_bot" - must be unique and end with "bot")
6. **Copy the bot token** it gives you (looks like: `123456:ABC-DEF1234ghIkl-zyx57W2v1u123ew11`)
7. Save this token somewhere safe

## Step 2: Set Up on Replit

1. Go to **https://replit.com** and sign up (free)
2. Click **Create** → **Import from GitHub**
3. Paste this GitHub URL: `https://github.com/your-repo` (we'll give you the actual repo link)
   - OR manually create a new Replit project and upload the files
4. In your Replit project:
   - Create a file called `main.py` and paste the bot code
   - Create a file called `requirements.txt` and paste the dependencies
5. Click the **Secrets** icon (lock icon on left sidebar)
6. Add a new secret:
   - **Key:** `BOT_TOKEN`
   - **Value:** Paste the token from BotFather
7. Click **Run**

## Step 3: Start Using It

1. On your phone, open Telegram
2. Search for your bot username (the one you created in Step 1)
3. Click **Start**
4. Create a group with your babe (or add the bot to an existing group)
5. Paste a TikTok link in the chat
6. The bot will automatically download and send the video back!

## Step 4: Keep It Running (Optional but Recommended)

Replit free tier can pause if inactive. To keep it running 24/7:

1. Go to **https://uptimerobot.com** (free)
2. Create a new "HTTP(s) Monitoring" monitor
3. Paste your Replit project URL (something like `https://your-project-name.replit.dev`)
4. Set interval to 5 minutes
5. This keeps your bot alive continuously

---

## Supported TikTok Links

The bot recognizes:
- `https://vt.tiktok.com/...` (short links)
- `https://www.tiktok.com/...` (full links)
- `https://vm.tiktok.com/...` (mobile links)

Just paste any TikTok link in the chat and it works!

---

## Troubleshooting

**Bot not responding?**
- Make sure you added it to a group/chat
- Check that the BOT_TOKEN is correct in Replit secrets
- Try `/start` command

**Video download fails?**
- The TikTok link might be invalid or the video might be deleted
- Try pasting the link again

**Bot stops working?**
- Replit might have paused it. Use UptimeRobot (Step 4) to keep it active
- Or manually click Run again

---

**Questions?** DM me and I'll help debug!
