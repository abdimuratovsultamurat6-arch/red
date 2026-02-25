"""import asyncio


from aiogram import Bot,Dispatcher
from aiogram.types import Message


TOKEN = "8208023210:AAEfcTjQKaY6JhFWsAW-gFxjb8ww_qiCoN4"

dp = Dispatcher()
bot = Bot(token = TOKEN)
dp = Dispatcher()

@dp.message()
async def echo_handler(message: Message):
    await message.answer(
        text = "BOT  TOLIQ ISKE TUSKEN JOQ !!!",
    )

async def main():
    print ("Bot eli toliq eistelmegen :")
    await dp.start_polling(bot)

asyncio.run(main())"""
import asyncio
from aiogram import Bot, Dispatcher
from config import TOKEN
from routers import router

bot = Bot(token=TOKEN)
dp = Dispatcher()


async def main():
    print("Bot is starting...")
    dp.include_router(router)
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())