import discord
from discord.ext import commands

# ==========================
# CONFIGURATION
# ==========================

TOKEN = "MTUyNzQxMjczMDUzMTkzODM5Nw.G5Xvi9.fi9pS6921biAE_zADNXHPyFQvUszQ1Dw0zEiLo"

ROLE_ID = 1527068651969187942      # ID du rôle
RULES_CHANNEL_ID = 1527076369035558983   # ID du salon règlement

# ==========================
# BOT
# ==========================

intents = discord.Intents.default()
intents.members = True
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)


class RulesView(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=None)

    @discord.ui.button(
        label="✅ J'accepte le règlement",
        style=discord.ButtonStyle.green,
        custom_id="accept_rules"
    )
    async def accept(self, interaction: discord.Interaction, button: discord.ui.Button):

        role = interaction.guild.get_role(1527068651969187942)

        if role is None:
            await interaction.response.send_message(
                "❌ Rôle introuvable.",
                ephemeral=True
            )
            return

        if role in interaction.user.roles:
            await interaction.response.send_message(
                "Tu as déjà accepté.",
                ephemeral=True
            )
            return

        await interaction.user.add_roles(role)

        await interaction.response.send_message(
            "✅ Merci ! Tu as maintenant accès au serveur.",
            ephemeral=True
        )


@bot.event
async def on_ready():

    print(f"✅ Connecté : {bot.user}")

    await bot.change_presence(
        activity=discord.Activity(
            type=discord.ActivityType.watching,
            name="NLZ Services"
        )
    )

    bot.add_view(RulesView())

    channel = bot.get_channel(1527076369035558983)

    if channel:

        embed = discord.Embed(
            title="📜 Règlement",
            description="""
Bienvenue sur **NLZ Services**.

• Respect obligatoire.
• Pas de spam.
• Pas de publicité.
• Respectez le staff.
• Aucune arnaque.

Cliquez sur le bouton ci-dessous pour accéder au serveur.
""",
            color=0xFFD700
        )

        await channel.send(embed=embed, view=RulesView())


bot.run("MTUyNzQxMjczMDUzMTkzODM5Nw.G5Xvi9.fi9pS6921biAE_zADNXHPyFQvUszQ1Dw0zEiLo")