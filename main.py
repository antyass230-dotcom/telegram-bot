from aiogram import Bot, Dispatcher
from aiogram.filters import Command
from aiogram.types import Message
import asyncio

TOKEN = "8082974514:AAFicfdLTntn3IjQPAWXtavtUcJjHUVe7og"

bot = Bot(token=TOKEN)
dp = Dispatcher()

@dp.message(Command("start"))
async def start(message: Message):
    await message.answer("🐜 Bonjour ! Bienvenue sur AntBot.")

async def main():
    print("Le bot est lancé...")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())


