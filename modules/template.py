import discord
from discord.ext import commands
from discord import app_commands
#import os

#It's a simple template for creating a cog

class TemplateCog(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
        # If necessary, you can get the bot's maindir variable (bot's root directory) from the main file.
        #bot_maindir = getattr(bot, "maindir", None)
        #if bot_maindir and os.path.isdir(bot_maindir):
        #    self.maindir = bot_maindir
        #else:
        #    print("[template.py] Cannot load bot root directory! Setting up path to module file as root directory...")
        #    self.maindir = os.path.dirname(os.path.abspath(__file__))

    @commands.command(name='test', help="Test command")
    async def test_prefix(self, ctx):
        await ctx.send("Test message")

    @app_commands.command(name='test', description="Test command")
    async def test_slash(self, interaction: discord.Interaction):
        await interaction.response.send_message("Test message")

    # You can also use both at once:
    #@commands.hybrid_command(name='test', help="Test command", description="Test command")
    #async def test_hybrid(self, ctx):
    #    await ctx.send("Test message")

async def setup(bot):
    await bot.add_cog(TemplateCog(bot)) 