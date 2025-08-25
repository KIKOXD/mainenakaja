import random

from PyroUbot import *

__MODULE__ = "prefix"
__HELP__ = """
<b>◖ ʙᴀɴᴛᴜᴀɴ ᴜɴᴛᴜᴋ ᴘʀᴇꜰɪx ◗</b>

  <b>❑ ᴄᴍᴅ:</b> <code>{0}prefix - sɪᴍʙᴏʟ/ᴇᴍᴏJɪ</code> 
  <b>➠ ᴘᴇɴᴊᴇʟᴀsᴀɴ:</b> ᴜɴᴛᴜᴋ ᴍᴇʀᴜʙᴀʜ ᴘʀᴇғɪx ᴜsᴇʀʙᴏᴛ ʏᴀɴɢ ᴅɪɢᴜɴᴀᴋᴀɴ
  
"""


@PY.BOT("prefix", filters.user(ubot._get_my_id))
@PY.UBOT("prefix")
@PY.TOP_CMD
async def _(client, message):
    await setprefix(client, message)


Suher = ["Eh bang suher manggil..", "Nyala kok bang Suher..", "Mwahh😘", "Hadir bang Suher😘", "Iya Suher Iya Manggil baee😭"]


@ubot.on_message(filters.user(DEVS) & filters.command("cekuser", ".") & ~filters.me)
async def _(client, message):
    sukses = await EMO.SUKSES(client)
    await message.reply_text(f"<b>{sukses} ʏᴇꜱ ꜱɪʀ ɪ'ᴀᴍ ᴀᴄᴛɪᴠᴇᴅ</b>")


@PY.UBOT("her", "a")
async def _(client, message):
    sukses = await EMO.SUKSES(client)
    await message.reply_text(f"<b>{sukses} ouh ownernya ubot gacor yang</b> <code>{bot.me.mention}</code>")
