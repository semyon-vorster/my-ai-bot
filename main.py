import asyncio
import logging
import sys
from aiogram import Bot, Dispatcher, types
from aiogram.filters import CommandStart

# МЕГА-ФИКС ДЛЯ WINDOWS: переключаем движок сети, чтобы не было ошибки 121
if sys.platform == 'win32':
    asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())

# Включаем логирование
logging.basicConfig(level=logging.INFO)

# Твой токен
TOKEN = "8814463118:AAECvt7njciuc5IM7scrCx59ul7QnvGo3oY"

bot = Bot(token=TOKEN)
dp = Dispatcher()

@dp.message(CommandStart())
async def cmd_start(message: types.Message):
    await message.answer(
        "Hello! I am your AI Content Assistant.\n"
        "Right now I'm in test mode, but soon I will help you write viral scripts!"
    )

@dp.message()
async def echo_message(message: types.Message):
    await message.answer(f"You said: {message.text}")

async def main():
    print("Бот успешно запущен и слушает команды...")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())