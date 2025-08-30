import discord
import requests
import json
import os
from dotenv import load_dotenv

load_dotenv()           # this loads the .env file
TOKEN = os.getenv("DISCORD_TOKEN")
print(TOKEN)            # temporary debug line to check it works


def jewb_meme():
    jaweb=requests.get('https://meme-api.com/gimme')
    json_data=json.loads(jaweb.text)
    return json_data['url']

class MyClient(discord.Client):
    async def on_ready(self):
        print('Logged on as {0}!'.format(self.user))
    async def on_message(self,message):
        if message.author == self.user:
            return
        
        if message.content.startswith('$meme'):
            meme_url=jewb_meme()
            await message.channel.send(meme_url)

intents = discord.Intents.default()
intents.message_content= True

Client = MyClient(intents=intents)
Client.run(TOKEN)