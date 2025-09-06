import asyncio, discord, config, utils
from discord.ext import commands

intents = discord.Intents.default()
intents.members = True
bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"بات آماده است: {bot.user}")
    guild = bot.get_guild(int(config.GUILD_ID))
    if guild:
        utils.save_users(guild, config.DATA_FILE)

@bot.event
async def on_member_join(member):
    utils.save_users(member.guild, config.DATA_FILE)
    print(f"عضو جدید: {member.name}")

@bot.event
async def on_member_remove(member):
    utils.save_users(member.guild, config.DATA_FILE)
    print(f"عضو حذف شد: {member.name}")

async def renew_users():
    while True:
        await asyncio.sleep(1200)
        guild = bot.get_guild(int(config.GUILD_ID))
        if guild:
            utils.save_users(guild, config.DATA_FILE)
            print("لیست هر ۲۰ دقیقه به‌روز شد.")

if config.PROXY_URL:
    import socks, socket
    socks.set_default_proxy(socks.SOCKS5, **socks.parse_proxy_url(config.PROXY_URL))
    socket.socket = socks.socksocket

async def main():
    bot.loop.create_task(renew_users())
    await bot.start(config.BOT_TOKEN)

if __name__ == "__main__":
    asyncio.run(main())
