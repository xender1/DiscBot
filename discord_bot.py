# bot.py
import os

import discord
from discord import app_commands
from dotenv import load_dotenv

load_dotenv()
TOKEN = os.getenv('DISCORD_TOKEN')
GUILD_ID = os.getenv('GUILD_ID')

intents = discord.Intents.default()
intents.message_content = True
client = discord.Client(intents=intents)

tree = app_commands.CommandTree(client)
guild = discord.Object(id=int(GUILD_ID))

#Client Events
@client.event
async def on_ready():
    await tree.sync(guild=guild)
    print(f'We have successfully logged in as {client.user}')

@client.event
async def on_message(message):
    if message.author == client.user:
        return

    if message.content.lower() == 'hello':
        await message.channel.send(f'Hello, {message.author.display_name}!')
        return

    if message.content.lower() == 'bye':
        await message.channel.send(f'See you later, {message.author.display_name}!')
        return



#Slash Commands
@tree.command(name="notification", description="Post a message to the notifications channel", guild=guild)
async def post(interaction: discord.Interaction, message: str):
    notifications = discord.utils.get(interaction.guild.text_channels, name='notifications')
    if notifications:
        await notifications.send(message)
        await interaction.response.send_message(f'Sent message #notifications: {message}', ephemeral=True)
    else:
        await interaction.response.send_message('Could not find a channel named "notifications".', ephemeral=True)


client.run(TOKEN)
