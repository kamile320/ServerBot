import discord
from discord.ext import commands
from discord import app_commands
from dotenv import load_dotenv
from google import genai
from google.genai import types
import datetime, os



#Messages-Informations-Errors
AI_cmd_describe          = "Prompt/question for AI."
AI_cmd_description       = "Your prompt/question."
AI_cmd_incomplete        = "Incomplete command.\nType your question after command."
AI_token_not_found       = "AI token not found. Enter valid Gemini API token in the '.env' file to use this command."
AI_not_answered          = "AI couldn't answer this question; returned None.\nMaybe it cannot find information."
AI_mgr_help              = "See information about the module or create missing '.env' file entries."
AI_mgr_desc              = "{ about | changelog | update-env }"
AI_mgr_not_allowed       = "You're not allowed to use this mode."
AI_mgr_update_successful = "Successfully updated the .env file. Fill it with proper values and restart the bot."



class GeminiAI(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
        bot_maindir = getattr(bot, "maindir", None)
        if bot_maindir and os.path.isdir(bot_maindir):
            self.maindir = bot_maindir
        else:
            print("[AI] Cannot load bot root directory! Setting up path to module file as root directory...")
            self.maindir = os.path.dirname(os.path.abspath(__file__))

        try:
            load_dotenv(f"{self.maindir}/.env")
        except Exception as err:
            print(f"[AI] Cannot load .env file! Exception: {err}")

        self.ai_token = os.getenv('AI_token') or ''
        if self.ai_token == '': self.ai_token = None

        self.ver = "1.0"
        # If you want to make gemini think it's your discord bot, you can get version and name attributes from your main file (if you set it up first).
        # If not, just replace '{self.ver}' and 'GeminiAI' values if you want to use them.
        self.rootver   = getattr(bot, "version", f"{self.ver}")
        self.rootname  = getattr(bot, "name", "GeminiAI")
        self.admin_usr = os.getenv('admin_usr') or ''
        self.ai_model  = os.getenv('AI_model') or 'gemini-2.5-flash'
        self.ai_client = genai.Client(api_key=f"{self.ai_token}")
        self.ai_chat   = f'{self.maindir}/AI_chat'                            # Directory where longer Gemini responses are saved.
        self.extendedErrMess = str(os.getenv('extendedErrMess')).lower()
        self.accept_value = ['true', 'enabled', 'ena', 'yes', 'y', '1', 1, True]

        self.ai.help = self.ai.app_command.description = f"Talk with AI. Uses {self.ai_model} model."


    #LogMessage
    def logMessage(self, info):
        time = datetime.datetime.now().strftime('%d.%m.%Y %H:%M:%S')
        with open(f'{self.maindir}/Logs.txt', 'a', encoding='utf-8') as logs:
            logs.write(f'[{time}] {info}\n')

    #PrintMessage
    def printMessage(self, info):
        time = datetime.datetime.now().strftime('%d.%m.%Y %H:%M:%S')
        print(f'[{time}] {info}')



    #1
    @commands.hybrid_command(
        name='ai'
    )
    @app_commands.describe(
        question=AI_cmd_describe
    )
    async def ai(self,
        ctx, *, 
        question = commands.parameter(description=AI_cmd_description, default=None)
    ):
        await ctx.defer()
        if self.ai_token is None:
            await ctx.reply(AI_token_not_found)
            return
        if question is None:
            await ctx.reply(AI_cmd_incomplete)
            return
        try:
            response = self.ai_client.models.generate_content(
                model=f"{self.ai_model}", 
                contents=f"{question}",
                config=types.GenerateContentConfig(
                    system_instruction=[f'{os.getenv("instructions")}', f'You are {self.rootname} v{self.rootver} Discord Bot based on your language model ({self.ai_model}).'],
                    tools=[
                        types.Tool(
                            google_search=types.GoogleSearch()
                        )
                    ]
                )
            )
            message = response.text
            if message is None:
                await ctx.send(AI_not_answered)
                return
            if self.extendedErrMess in self.accept_value:
                length = f"Information[AI]: Length of the bot's response is {len(message)}."
                self.printMessage(length)
                self.logMessage(length)
            if len(message) <= 2000:
                await ctx.reply(message)
            else:
                if os.path.exists(self.ai_chat) == False:
                    os.makedirs(self.ai_chat)
                name = f"ai_response_{datetime.datetime.now().strftime('%d.%m.%Y_%H-%M-%S')}.txt"
                with open(f"{self.ai_chat}/{name}", 'w', encoding='utf-8') as file:
                    file.write(message)
                await ctx.reply(file=discord.File(f"{self.ai_chat}/{name}"))
        except Exception as err:
            await ctx.reply(f"Something went wrong, possible cause:\n{err}")

            error_message = f"DiscordCommandException[AI]: {err}"
            self.printMessage(error_message)
            self.logMessage(error_message)


    #2
    @commands.hybrid_command(
        name='aimgr',
        help=AI_mgr_help
    )
    @app_commands.describe(
        mode=AI_mgr_desc
    )
    async def aimgr(
        self, ctx,
        mode = commands.parameter(description=AI_mgr_desc)
    ):
        if mode.lower() == 'about':
            await ctx.reply(f"""
***GeminiAI Discord Bot Module***
Use Gemini from Google as a chatbot on your Discord server.

Version: {self.ver}
Created By: [Kamile320](<https://github.com/kamile320>)
Source: [GitHub](<https://github.com/kamile320/GeminiAI-discord-module>)

`.ai <prompt>` - Talk with AI. Uses Gemini API.

`.aimgr <mode>` - Manage GeminiAI module.
 - about - See this message.
 - changelog - See changelog of the module.
 - update-env - Add required variables to the '.env' file. If new values were entered while running the bot, it's recommended to restart your discord bot.
""")

        elif mode.lower() == 'changelog':
            await ctx.reply(f"""[GeminiAI module v{self.ver}]
    Changelog:
- v1.0: Initial release
- Moved AI command from ServerBot project to separate module.
- Added '.aimgr' command to see information about the module or create missing '.env' file entries.
- Small improvements to code.
""")

        elif mode.lower() == 'update-env':
            if str(ctx.message.author.id) not in self.admin_usr:
                await ctx.send(AI_mgr_not_allowed)
                return
            try:
                await ctx.send("Updating the .env file...")
                with open(f'{self.maindir}/.env', 'a', encoding='utf-8') as env:
                    env.write("\n#AI\nAI_token = ''\nAI_model = 'gemini-2.5-flash'\ninstructions = 'Always answer in users language. Be precise and truthseeking. Do not answer to illegal, harmful, sexual or violent content.'\nadmin_usr = ['']\nextendedErrMess = 'No'")
                await ctx.send(AI_mgr_update_successful)
            except Exception as err:
                await ctx.reply(f"Failed to update the .env file: {err}")
        else:
            await ctx.reply(f"Wrong mode selected.\n`.aimgr {AI_mgr_desc}`")


async def setup(bot):
    await bot.add_cog(GeminiAI(bot)) 