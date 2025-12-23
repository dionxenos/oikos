import discord
from discord.ext import commands
from loguru import logger
from config import get_settings

settings = get_settings()

intents = discord.Intents.all()

bot = commands.Bot(command_prefix=settings.PREFIX, intents=intents)
discord.opus.load_opus("/opt/homebrew/opt/opus/lib/libopus.dylib")
voice_clients = {}


@bot.event
async def on_ready():
    await bot.tree.sync()
    logger.info(f"Logged in as {bot.user}")


@bot.command(name="play", description="Play an MP3 URL in your voice channel")
async def play(
    ctx: commands.Context,
    url: str = settings.STREAM_URL,
):
    if not ctx.author.voice or not ctx.author.voice.channel:
        await ctx.send("❌ You must be in a voice channel")
        return

    channel = ctx.author.voice.channel
    guild = ctx.guild

    vc = voice_clients.get(guild.id)

    if vc and vc.is_connected():
        await vc.disconnect()

    vc = await channel.connect()
    voice_clients[guild.id] = vc

    ffmpeg_opts = {
        "before_options": "-reconnect 1 -reconnect_streamed 1 -reconnect_delay_max 5 -fflags nobuffer -flags low_delay -probesize 32 -analyzeduration 0",
        "options": "-vn",
    }

    source = discord.FFmpegPCMAudio(url, **ffmpeg_opts)
    vc.play(source)

    await ctx.send("▶️ **BANGERS**")


@bot.command(name="stop", description="Stop music and leave the channel")
async def stop(ctx: commands.Context):
    vc = voice_clients.get(ctx.guild.id)

    if not vc:
        await ctx.send("❌ I'm not in a voice channel")
        return

    await vc.disconnect()
    voice_clients.pop(ctx.guild.id, None)

    await ctx.send("⏹️ Stopped")


@bot.command(name="ping", description="Check if the bot is alive")
async def ping(ctx: commands.Context):
    await ctx.send("Pong! 🏓")


if __name__ == "__main__":
    bot.run(settings.DISCORD_TOKEN)
