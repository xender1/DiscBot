# bot.py
import os
from dotenv import load_dotenv
import logging
import random

import discord
from discord import app_commands


discord.utils.setup_logging(level=logging.DEBUG)

load_dotenv()
DISCORD_TOKEN = os.getenv('DISCORD_TOKEN')
GUILD_ID = os.getenv('GUILD_ID')

intents = discord.Intents.all()
#intents.message_content = True
client = discord.Client(intents=intents)

tree = app_commands.CommandTree(client) 
guild = discord.Object(id=int(GUILD_ID)) #locked to one server atm for quick updates of /


#TODO: class MyClient(discord.Client):


#Client Events
@client.event
async def on_ready():
    await tree.sync(guild=guild)
    print(f'Bot successfully logged in as {client.user}')

@client.event
async def on_member_join(member: discord.Member):
    """Welcome message when new user joins the server"""
    welcome_channel = discord.utils.get(member.guild.text_channels, name='welcome')
    if welcome_channel:
        await welcome_channel.send(f'Welcome to the server, {member.mention}!')

@client.event
async def on_message(message: discord.Message):
    """Bot responds to certain messages"""
    if message.author == client.user:
        return

    if message.content.lower() == '!hello':
        await message.channel.send(f'Hello, {message.author.display_name}!')
        return

    if message.content.lower() == '!bye':
        await message.channel.send(f'See you later, {message.author.display_name}!')
        return

#some logging for editted/deleted messages
@client.event
async def on_message_edit(before: discord.Message, after: discord.Message):
    log_channel = discord.utils.get(before.guild.text_channels, name='logging')
    if log_channel:
        await log_channel.send(f'{before.author.mention} editted. Before: {before.content} - to - {after.content}')
    return

@client.event 
async def on_message_delete(message: discord.Message):
    log_channel = discord.utils.get(message.guild.text_channels, name='logging')
    if log_channel:
        await log_channel.send(f'{message.author.mention} deleted: {message.content} from {message.channel.mention}')
    return


#Slash Commands
@tree.command(name="notification", description="Post a message to the notifications channel", guild=guild)
async def notification(interaction: discord.Interaction, message: str):
    notifications = discord.utils.get(interaction.guild.text_channels, name='notifications')
    if notifications:
        await notifications.send(message)
        await interaction.response.send_message(f'Sent message #notifications: {message}', ephemeral=True)
    else:
        await interaction.response.send_message('Could not find a channel named "notifications".', ephemeral=True)

@tree.command(name="roll", description="Roll a random number from 1 to max", guild=guild)
async def roll(interaction: discord.Interaction, max: int):
    result = random.randint(1, max)
    await interaction.response.send_message(f'🎲 {interaction.user.display_name} rolled: {result} out of {max}')

@tree.command(name="age", description="Shows when you joined the server", guild=guild)
async def age(interaction: discord.Interaction, show: bool = True):
    if interaction.user.joined_at:
        await interaction.response.send_message(f'{interaction.user.display_name} joined at {discord.utils.format_dt(interaction.user.joined_at)}.', ephemeral=show)
    else:
        await interaction.response.send_message(f'{interaction.user.display_name}: Unable to retrieve joined date.', ephemeral=show)

@tree.command(name="join", description="Bot joins the General voice channel", guild=guild)
async def join(interaction: discord.Interaction, channel: str):
    voice_channel = discord.utils.get(interaction.guild.voice_channels, name=channel)
    if voice_channel:
        await voice_channel.connect()
        await interaction.response.send_message(f'Joined {voice_channel.name}', ephemeral=True)
    else:
        await interaction.response.send_message(f'Could not find voice channel "{channel}".', ephemeral=True)

#display rank
@tree.command(name="rank", description="Display rank", guild=guild)
async def rank(interaction: discord.Interaction, username: str):
    return


client.run(DISCORD_TOKEN)
