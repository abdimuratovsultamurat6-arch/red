import asyncio
from aiogram import Bot, Dispatcher, F
from aiogram.types import Message, ReplyKeyboardMarkup, KeyboardButton
from aiogram.filters import CommandStart

TOKEN = "8208023210:AAEfcTjQKaY6JhFWsAW-gFxjb8ww_qiCoN4"

bot = Bot(token=TOKEN)
dp = Dispatcher()

# ================= DATA =================

teams = {
    "NAVI": {
        "since": 2009,
        "players": {
            "s1mple": {"role": "AWPer", "trophies": 20, "since": 2016},
            "b1t": {"role": "Rifler", "trophies": 10, "since": 2020},
        }
    },
    "G2": {
        "since": 2015,
        "players": {
            "NiKo": {"role": "Entry Fragger", "trophies": 15, "since": 2020},
            "m0NESY": {"role": "AWPer", "trophies": 8, "since": 2022},
            "Tesses":{"role":"Lurker"}
        }
    }
}

top_roles = {
    "top awp": ["s1mple", "m0NESY", "ZywOo", "broky", "device"],
    "top lurker": ["ropz", "blameF", "electroNic", "Perfecto", "rain"],
    "tOP entry": ["NiKo", "YEKINDAR", "Twistzz", "rain", "stavn"],
    "top deagle": ["NiKo", "s1mple", "ropz", "Twistzz", "electroNic"],
}

# ================= KEYBOARD =================

main_keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="🏆 Komandalar")],
        [KeyboardButton(text="🔥 TOP 5")],
        [KeyboardButton(text="🔎 O‘yinchi qidirish")]
    ],
    resize_keyboard=True
)

# ================= START =================

@dp.message(CommandStart())
async def start_handler(message: Message):
    await message.answer(
        "🎮 CS2 PRO BOT\nKerakli bo‘limni tanlang:",
        reply_markup=main_keyboard
    )

# ================= TEAMS =================

@dp.message(F.text == "🏆 Komandalar")
async def show_teams(message: Message):
    text = "Mavjud komandalar:\n\n"
    for team in teams:
        text += f"• {team}\n"
    await message.answer(text)

@dp.message()
async def team_info(message: Message):
    text = message.text

    # TEAM INFO
    if text in teams:
        team = teams[text]
        info = f"🏆 {text}\nTashkil topgan: {team['since']}\n\nO‘yinchilar:\n"
        for player in team["players"]:
            info += f"• {player}\n"
        await message.answer(info)
        return

    # PLAYER SEARCH
    for team_name, team_data in teams.items():
        if text in team_data["players"]:
            player = team_data["players"][text]
            await message.answer(
                f"🎮 Nick: {text}\n"
                f"🏆 Komanda: {team_name}\n"
                f"🎯 Role: {player['role']}\n"
                f"🥇 Sovrinlari: {player['trophies']}\n"
                f"📅 Jamoada: {player['since']} yildan beri"
            )
            return

    # TOP 5
    if text == "🔥 TOP 5":
        msg = "Top rollarni tanlang:\n\n"
        for role in top_roles:
            msg += f"{role}\n"
        await message.answer(msg)
        return

    if text in top_roles:
        players = top_roles[text]
        msg = f"{text}\n\n"
        for i, p in enumerate(players, 1):
            msg += f"{i}. {p}\n"
        await message.answer(msg)
        return

# ================= RUN =================

async def main():
    print("Bot ishga tushdi 🚀")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())