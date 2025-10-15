FRIEND MOVIES - Heroku deploy package
=====================================

Files included:
- bot.py           : Main bot script (already filled with your API_ID, API_HASH, BOT_TOKEN)
- requirements.txt : Python dependencies
- Procfile         : For Heroku to run the worker
- README.md        : This file

How to deploy on Heroku (quick):
1. Go to https://heroku.com and log in.
2. Create a new App (give it a unique name).
3. In the "Deploy" tab, choose "GitHub" and connect your repository,
   OR use "Deploy > Deploy Branch" after you push these files to a GitHub repo.
   (If you don't want GitHub, you can use Heroku CLI to deploy this folder.)
4. In the "Settings" tab, open "Config Vars" and add the following keys:
   - API_ID      = 28039161
   - API_HASH    = f20b118b4eb69d28a16d25e516692fd9
   - BOT_TOKEN   = 8388532471:AAGAJKMxZ_S6Dn-x4hDKx7o90vTuzxqL0pA
   - FORCE_CHANNEL = @FRIEND_MOVIES
   - OLD_BOT = @DARSHAN_Kannada_Movies_bot
5. In "Resources" enable the worker dyno (turn it ON).
6. Wait a minute — your bot should be online. Open the bot in Telegram and send /start.

Notes and troubleshooting:
- Make sure your new bot is admin in @FRIEND_MOVIES channel (View Members permission).
- Make sure the old bot @DARSHAN_Kannada_Movies_bot is online and can accept messages.
- If responses are slow, increase the waiting timeout in bot.py loop (currently 20s).
- For advanced caching or button handling you can add MongoDB and extend the script.

If you want, I can also push these files to a GitHub repo for you or show exact Heroku UI clicks.
