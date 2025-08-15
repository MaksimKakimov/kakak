import discord
from discord import app_commands
from discord.ext import commands
import datetime

TOKEN = "MTQwNTk5NjY0MjY4NzEyNzc2NA.GQ1kea.Jh9om69IL9xaRgHMo074VDwp9AAdJNfsUodoes"
ANNOUNCE_CHANNEL_ID = 1405000253274329099
ROLE_ID = 1404987411259330570

intents = discord.Intents.default()
bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"✅ Logged in as {bot.user}")
    try:
        synced = await bot.tree.sync()
        print(f"Slash commands synced: {len(synced)}")
    except Exception as e:
        print(e)

@bot.tree.command(name="match", description="Отправить расписание матча")
@app_commands.describe(team1="Первая команда", team2="Вторая команда", date="Дата в формате DD-MM-YYYY", time="Время в формате HH:MM")
async def match(interaction: discord.Interaction, team1: str, team2: str, date: str, time: str):
    try:
        match_datetime = datetime.datetime.strptime(f"{date} {time}", "%d-%m-%Y %H:%M")
        timestamp = f"<t:{int(match_datetime.timestamp())}:F>"

        embed = discord.Embed(title="📢 Match Announcement", color=0x2ecc71)
        embed.add_field(name="🏟 Teams", value=f"{team1} vs {team2}", inline=False)
        embed.add_field(name="📅 Date & Time", value=timestamp, inline=False)

        channel = bot.get_channel(ANNOUNCE_CHANNEL_ID)
        if channel:
            await channel.send(f"<@&{ROLE_ID}>", embed=embed)
            await interaction.response.send_message("✅ Объявление отправлено!", ephemeral=True)
        else:
            await interaction.response.send_message("❌ Канал не найден.", ephemeral=True)
    except ValueError:
        await interaction.response.send_message("❌ Формат даты/времени: DD-MM-YYYY HH:MM", ephemeral=True)

bot.run(TOKEN)
