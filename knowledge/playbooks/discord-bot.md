title: A Discord bot on the Pi
keywords: discord bot, discord, bot, sunucu botu, slash command
1. The user creates the application and bot in Discord's developer portal and gives the token.
2. Use discord.py in a venv; enable only the intents the bot needs.
3. Keep the token in an env file, never in code shared with others.
4. Run as a service and log errors.
Pitfalls: message content intent not enabled; leaking the token.
