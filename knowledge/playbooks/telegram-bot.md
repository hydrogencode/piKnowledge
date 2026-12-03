title: A Telegram bot on the Pi
keywords: telegram bot, telegram, bot yap, mesaj gönder, chat bot, bildirim botu
1. The user creates the bot with BotFather in Telegram and gives the token; store it in an env file readable only by the service.
2. Use python-telegram-bot or plain HTTPS requests to the Bot API.
3. Restrict commands to the user's chat ID so strangers cannot control the Pi.
4. Run it as a systemd service with Restart=on-failure.
Pitfalls: token in code or logs; bot accepting commands from anyone.
