import asyncio
import random
import os
from dotenv import load_dotenv
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from telethon import TelegramClient
from telethon.errors import UsernameInvalidError, UsernameNotOccupiedError

load_dotenv()

# Загрузка из .env
TOKEN = os.getenv("BOT_TOKEN")
api_id = int(os.getenv("API_ID"))
api_hash = os.getenv("API_HASH")

bot = Bot(token=TOKEN)
dp = Dispatcher()
client = TelegramClient('anon', api_id, api_hash)

async def check_nicks():
    chars = "abcdefghijklmnopqrstuvwxyz"
    found = []
    for _ in range(30):
        nick = "".join(random.choices(chars, k=5))
        try:
            await client.get_entity(nick)
        except (UsernameInvalidError, UsernameNotOccupiedError, ValueError):
            found.append(f"@{nick}")
            if len(found) >= 5: break
        await asyncio.sleep(0.3)
    return found

@dp.message(Command("start"))
async def start(msg: types.Message):
    await msg.answer("Привет! Пиши /find для поиска свободных ников (5 букв).")

@dp.message(Command("find"))
async def find(msg: types.Message):
    await msg.answer("🔎 Сканирую...")
    nicks = await check_nicks()
    if nicks:
        await msg.answer(f"✅ Нашел:\n" + "\n".join(nicks))
    else:
        await msg.answer("Ничего не нашел.")

async def main():
    await client.start()
    await dp.start_polling(bot)

if __name__ == '__main__':
    asyncio.run(main())