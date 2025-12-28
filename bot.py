import asyncio
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

# Bot tokeningizni bu yerga yozing
TOKEN = "8251299546:AAG624Of8jxXL-TytcEY7B4x9zs2qFKZyDU"

# Bot va Dispatcher yaratamiz
bot = Bot(token=TOKEN)
dp = Dispatcher()

# 2 ta tugma yaratamiz
button1 = KeyboardButton(text="1-tugma: Haqida")     # Birinchi tugma matni
button2 = KeyboardButton(text="2-tugma: Aloqa")     # Ikkinchi tugma matni

# Tugmalarni bir qatorga joylashtiramiz (2 ta ustun bo'lishi mumkin, lekin hozir 1 qatorga)
keyboard = ReplyKeyboardMarkup(
    keyboard=[[button1, button2]],   # 2 ta tugma bir qatorda
    resize_keyboard=True,           # Tugmalar ekranga moslashadi
    one_time_keyboard=False         # Tugmalar doimiy ko'rinsin
)

# /start buyrug'iga javob — tugmalar bilan birga salom xabari
@dp.message(Command("start"))
async def start_handler(message: types.Message):
    await message.answer(
        "Salom! Men oddiy Telegram botman. 😊\n"
        "Quyidagi tugmalardan birini tanlang:",
        reply_markup=keyboard   # Tugmalarni qo'shamiz
    )

# 1-tugmaga bosilganda ishlaydigan funksiya
@dp.message(lambda message: message.text == "1-tugma: Haqida")
async def about_handler(message: types.Message):
    await message.answer(
        "📌 Bu bot misol uchun yaratilgan.\n"
        "Aiogram 3.x bilan ishlaydi.\n"
        "Yana ko'proq funksiya qo'shish mumkin!"
    )

# 2-tugmaga bosilganda ishlaydigan funksiya
@dp.message(lambda message: message.text == "2-tugma: Aloqa")
async def contact_handler(message: types.Message):
    await message.answer(
        "📞 Aloqa uchun:\n"
        "@sizning_usernamingiz\n"
        "Yoki email: example@mail.com"
    )

# Oddiy matnli xabarlarga echo javob (tugma bo'lmasa)
@dp.message()
async def echo_handler(message: types.Message):
    await message.answer(f"Siz yozdingiz: {message.text}\nMen echo botman! 👻")

# Botni ishga tushirish
async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())