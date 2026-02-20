import asyncio


from aiogram import Bot,Dispatcher
from aiogram.types import Message


TOKEN = "8208023210:AAEfcTjQKaY6JhFWsAW-gFxjb8ww_qiCoN4"

dp = Dispatcher()
bot = Bot(token = TOKEN)
dp = Dispatcher()

@dp.message()
async def echo_handler(message:types.Message):
    await message.answer(
        text = "BOT  TOLIQ ISKE TUSKEN JOQ !!!",
    )

async def main():
    print ("Bot eli toliq eistelmegen :")
    await dp.start_polling(bot)

asyncio.run(main())