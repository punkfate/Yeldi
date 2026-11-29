from bot import BOT_TOKEN, bot

if __name__ == "__main__":
    if not BOT_TOKEN:
        raise SystemExit(
            "Falta DISCORD_BOT_TOKEN. Configúralo como variable de entorno en tu hosting."
        )
    bot.run(BOT_TOKEN)
