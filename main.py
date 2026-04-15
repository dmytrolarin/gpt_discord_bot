"""Main module for running the Discord bot."""

from modules import discord, gpt


def main():
    '''Main function responsible for starting the bot.'''

    # Start the bot using the specified token
    discord.bot_client.run(token=discord.TOKEN)

# If this file is run directly (not imported into other files)
if __name__ == '__main__':
    # Start the bot by calling the main function
    main()



