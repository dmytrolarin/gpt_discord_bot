"""
Module for working with the Discord API.

This file contains the bot's interaction logic with a Discord server,
including receiving, processing, and sending messages.
"""

from discord import Intents, Client
from dotenv import load_dotenv
import os
from .gpt import get_response_from_chatgpt

# Load the contents of the ".env" file
load_dotenv()
# Get the token from the .env file that grants access to the Discord bot
TOKEN = os.getenv('DISCORD_BOT_TOKEN')

# Object that defines the bot's access to various Discord events
intents = Intents.default()
# Allow the bot to read message content
intents.message_content = True
# Bot object
bot_client = Client(intents=intents)

# The @bot_client.event decorator marks on_ready() as an event handler
@bot_client.event
async def on_ready():
    '''Event handler that runs when the bot starts.'''
    
    # Print a message indicating that the bot has started
    print(f'Bot {bot_client.user} started!')

# The @bot_client.event decorator marks on_message() as an event handler
@bot_client.event
async def on_message(message):
    '''Event handler that runs when a message is received from a user.'''

    # If the message author is not the bot itself
    if message.author != bot_client.user:
        # Get the message content from the user
        message_content = message.content
        # Get a response from ChatGPT
        response = await get_response_from_chatgpt(message_content)
        # Get the message object to reply to by its id
        message_for_reply = await message.channel.fetch_message(message.id)
        # Send a reply to the user's message
        await message_for_reply.reply(response)

    




