
import os
import discord
from discord.ext import commands
from translator import translate_text
from dotenv import load_dotenv
load_dotenv()
from database.db_postgres import(
    initialize_database,
    log_translation_request,
    set_preferred_language,
    get_preferred_language
)

#Initialize the DB
initialize_database()

intents = discord.Intents.default()
bot = commands.Bot(command_prefix="!", intents=intents)

class PrivateToggleView(discord.ui.View):
    def __init__(self, original_text, translated_text):
        super().__init__(timeout=180)
        self.original_text = original_text
        self.translated_text = translated_text
        self.show_original = True
    @discord.ui.button(
        label = "View Translation",
        style = discord.ButtonStyle.primary,
        emoji = "🔄"
    )
    async def toggle_message(
        self,
        interaction: discord.Interaction,
        button: discord.ui.Button
    ):
        if self.show_original:
            self.show_original = False
            button.label = "View Original Message"
            content = f"Translated message: {self.translated_text}"
        else:
            self.show_original = True
            button.label = "View Translation"
            content = f"Original message: {self.original_text}"
        await interaction.response.edit_message(
            content=content,
            view=self
            )
#Button to display the orignal message
class OriginalMessageView(discord.ui.View):
    def __init__(self, original_message, translated_message):
        super().__init__(timeout=180)
        self.original_text = original_message
        self.translated_text = translated_message

    @discord.ui.button(
        label = "View Original Message",
        style = discord.ButtonStyle.primary,
        emoji = "📝"
    )
    async def view_original(
        self,
        interaction: discord.Interaction,
        button: discord.ui.Button
    ):
        await interaction.response.send_message(
            f"Original message: {self.original_text}",
            view = PrivateToggleView(
                self.original_text,
                self.translated_text
                ),
                ephemeral=True
    )
#Config. discord bot
@bot.event
async def on_ready():
    await bot.tree.sync()
    print(f"Bot is online as {bot.user}")
    print("Slash Commands have been synced.")

#Set users pref. language
@bot.tree.command(
    name="set_language",
    description = "Set your preferred language for translations."
)
async def set_language(interaction: discord.Interaction, language: str):
    user_id = interaction.user.id
    set_preferred_language(user_id, language)
    await interaction.response.send_message(
        f"Your preferred language has been set to {language}.",
        ephemeral=True)
#Retrieve users pref. language
@bot.tree.command(
    name="my_language",
    description = "Get your preferred language for translations."
)
async def my_language(interaction: discord.Interaction):
    user_id = interaction.user.id
    language = get_preferred_language(user_id)
    if language:
        message = f"Your preferred language is {language}."
    else:
        message = "You have not set a preferred language yet."
    await interaction.response.send_message(message, ephemeral=True)
@bot.tree.command(
    name="translate",
    description = "Translate a message to your preferred language."
)

async def translate(interaction: discord.Interaction, text: str):
    #Get user's preferred language
    target_language = get_preferred_language(interaction.user.id)
    if not target_language:
        await interaction.response.send_message(
            "Please set your preferred language first using /set_language.",
            ephemeral=True
        )
        return
    #Defer while the API processes the translation
    await interaction.response.defer()

    try:
        translated_text = translate_text(
            text,
            "en",
            target_language
        )

        log_translation_request(
            interaction.user.id, 
            "en",
            target_language,
            status="completed"
        )
        await interaction.followup.send(
            f"Translated to {target_language}: {translated_text}",
            view = OriginalMessageView(text, translated_text)
        )
    except Exception as error:
        print(f"Translation error: {error}")

        log_translation_request(
            interaction.user.id, 
            "en",
            target_language,
            status="failed"
        )

        await interaction.followup.send(
            "Translation failed. Please check text and try again.",
        )



#Start bot using environment variable

token = os.getenv("DISCORD_BOT_TOKEN") or os.getenv("DISCORD_TOKEN")
if not token:
    raise RuntimeError("DISCORD_BOT_TOKEN environment variable not set.")
bot.run(token)

