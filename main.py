main.py
import discord
intents = discord.Intents.default()
intents.message_content = True
client = discord.Client(intents=intents)
@client.event
async def on_ready():
print(‘Bot listo’)
@client.event
async def on_message(message):
if message.author == client.user:
return
if message.content.startswith(‘hola’):
await message.channel.send(‘¡Hola!)
client.run