# GPT Discord Bot

A simple Discord bot that reads user messages and replies with AI-generated responses using the OpenAI API.

## Features

- Connects to Discord using `discord.py`
- Sends user messages to OpenAI
- Replies directly in the same Discord channel
- Loads secrets from a local `.env` file
- Can be started locally or with a `Procfile`

## Project Structure

```text
gpt_discord_bot/
|- main.py
|- Procfile
|- requirements.txt
|- runtime.txt
|- modules/
|  |- discord.py
|  |- gpt.py
```

## Requirements

- Python 3.13.1
- A Discord bot token
- An OpenAI API key

## Environment Variables

Create a `.env` file in the project root with:

```env
DISCORD_BOT_TOKEN=your_discord_bot_token
OPENAI_SECRET_KEY=your_openai_api_key
```

## Installation

```bash
pip install -r requirements.txt
```

## Run Locally

```bash
python main.py
```

When the bot starts successfully, it logs a startup message in the console and begins listening for messages.

## How It Works

1. A user sends a message in Discord.
2. The bot receives that message through `modules/discord.py`.
3. The message text is passed to `modules/gpt.py`.
4. OpenAI generates a response.
5. The bot replies to the original message in Discord.

## Deployment

This project includes a `Procfile`:

```text
web: python main.py
```

That makes it easy to deploy on platforms that support Procfiles.

## Notes

- The bot currently uses the `gpt-4o-mini` model.
- Make sure the bot has permission to read messages and send replies in your Discord server.
- Never commit your `.env` file or API keys.
