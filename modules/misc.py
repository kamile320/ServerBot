import discord
from discord.ext import commands
from discord import app_commands
import os


class Misc(commands.Cog):
    def __init__(self, bot):
        self.bot = bot


            #Links_and_Servers
    #1
    @commands.hybrid_command(
        name='mcservs', 
        help="See addresses to Minecraft Servers.\nYou need to enter your own addresses."
    )
    async def mcservs(self, ctx):
        await ctx.send(f"""
    ```
    ====Minecraft Servers====
        <<Java Edition>>
    Serv1
        -Ver:
        -Addresss:

    Serv2
        -Ver:
        -Address:

        <<Bedrock Edition>>
    Serv3
        -Ver:
        -Address:
        -Port:
        -Link:
    ```""")


    #2
    @commands.hybrid_command(
        name='dscserv', 
        help="Send link to Discord Server."
    )
    async def dscserv(self, ctx):
        await ctx.send(os.getenv('dscserv_link'))


    #3
    @commands.hybrid_command(
        name='addbot', 
        help="Send invite link to add Bot to other servers."
    )
    async def addbot(self, ctx):
        try:
            await ctx.reply(os.getenv('addBot'))
        except Exception as err:
            await ctx.send(f"Something went wrong: {err}")


    #4
    @commands.hybrid_command(
        name='yt', 
        help="Send link to YouTube channels.\ntest1\ntest2")
    @app_commands.describe(
        ytname="YT channel name (you need to add entries manually)."
    )
    async def yt(self, ctx, ytname = commands.parameter(description="YT channel name (you need to add entries manually).", default=None)):
        if ytname is None:
            await ctx.send("Incomplete command. See '.help yt' for more info.")
            return
        
        # You can add more if/elif's as you need
        if ytname == 'test1':
            await ctx.send(f'test1') # Replace test1 with link to YouTube channel
        elif ytname == 'test2':
            await ctx.send(f'test2')
        else:
            await ctx.send("Wrong name")
            #Links_and_Servers-END



            #Test_Commands
    #1 - Old test command to check if bot responds. 
    #@commands.hybrid_command(name='test', help="test", tts=True)
    #async def test(self, ctx):
    #    await ctx.send(f'test {ctx.author.mention}')

    #2 - Would you like to have 9999+ unread messages? Do you love spam and discord notifications? Then this command is for you!  
    #@commands.command(name='ServerKiller', help="Don't use this...")
    #async def kill(self, ctx):
    #    while True:
    #        await ctx.send('@everyone')
            #Test_Commands-END



async def setup(bot):
    await bot.add_cog(Misc(bot)) 