from bot import BOT_TOKEN, bot

if __name__ == "__main__":
    if not BOT_TOKEN:
        raise SystemExit(
            "Falta DISCORD_BOT_TOKEN. Configúralo en el hosting o en un archivo .env "
            "junto a main.py."
        )
    bot.run(BOT_TOKEN)
