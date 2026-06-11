import asyncio
import logging
from aiogram import Bot, Dispatcher, F
from aiogram.filters import CommandStart, StateFilter
from aiogram.fsm.state import StatesGroup, State
from aiogram.fsm.context import FSMContext
from aiogram.types import Message, ReplyKeyboardMarkup, KeyboardButton, ReplyKeyboardRemove

# 1. BOT TOKEN VA ADMIN ID
BOT_TOKEN = "8732387331:AAEnQIrcNlseGsH9a_tTuc_DdIIVX_Z2WYk"  
ADMIN_ID = 7988011712

logging.basicConfig(level=logging.INFO)
bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

# 2. FOYDALANUVCHINING HOLATLARI (FSM)
class RegisterState(StatesGroup):
    waiting_for_name = State()
    waiting_for_surname = State()
    waiting_for_phone = State()

# 3. ADMIN KEYBOARD (TUGMALARI)
admin_keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="📊 Talabalar soni"), KeyboardButton(text="📝 Yangi arizalar")]
    ],
    resize_keyboard=True
)

# 4. RO'YXATDAN O'TGAN FOYDALANUVCHILAR UCHUN ASOSIY TUGMALAR
user_main_keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="📚 Mavjud kurslar")],
        [KeyboardButton(text="📞 Biz bilan bog'lanish")]
    ],
    resize_keyboard=True
)

# Ma'lumotlarni vaqtincha saqlash uchun baza
registered_students = []


# ==================== ADMIN PANELI ====================

@dp.message(CommandStart(), F.from_user.id == ADMIN_ID)
async def admin_start(message: Message):
    await message.answer(
        f"👋 Assalomu alaykum, Admin!\n"
        f"LinguaPro SRM botining boshqaruv paneliga xush kelibsiz.",
        reply_markup=admin_keyboard
    )

@dp.message(F.text == "📊 Talabalar soni", F.from_user.id == ADMIN_ID)
async def check_students_count(message: Message):
    count = len(registered_students)
    await message.answer(f"📈 Hozirgi vaqtda ro'yxatdan o'tgan jami talabalar: {count} ta")

@dp.message(F.text == "📝 Yangi arizalar", F.from_user.id == ADMIN_ID)
async def show_applications(message: Message):
    if not registered_students:
        await message.answer("Hozircha yangi arizalar yo'q.")
        return
    text = "📝 Ro'yxatdan o'tgan oxirgi talabalar:\n\n"
    for idx, student in enumerate(registered_students, 1):
        text += f"{idx}. {student['name']} {student['surname']} - {student['phone']}\n"
    await message.answer(text)


# ==================== TALABALAR RO'YXATDAN O'TISHI ====================

@dp.message(CommandStart(), F.from_user.id != ADMIN_ID)
async def user_start(message: Message, state: FSMContext):
    # Bu yerda ReplyKeyboardRemove() qo'shildi — start bosilganda ekrandagi hamma eski tugmalar yo'qoladi!
    await message.answer(
        "👋 Assalomu alaykum! LinguaPro o'quv markazining botiga xush kelibsiz.\n\n"
        "Kurslarga ro'yxatdan o'tish uchun iltimos **Ismingizni** kiriting:",
        parse_mode="Markdown",
        reply_markup=ReplyKeyboardRemove()
    )
    await state.set_state(RegisterState.waiting_for_name)

@dp.message(RegisterState.waiting_for_name)
async def get_name(message: Message, state: FSMContext):
    await state.update_data(name=message.text)
    await message.answer("Rahmat! Endi esa **Familiyangizni** kiriting:")
    await state.set_state(RegisterState.waiting_for_surname)

@dp.message(RegisterState.waiting_for_surname)
async def get_surname(message: Message, state: FSMContext):
    await state.update_data(surname=message.text)
    
    phone_keyboard = ReplyKeyboardMarkup(
        keyboard=[[KeyboardButton(text="📱 Kontaktni ulashish", request_contact=True)]],
        resize_keyboard=True,
        one_time_keyboard=True
    )
    await message.answer(
        "Oxirgi qadam! Pastdagi tugmani bosish orqali **Telefon raqamingizni** ulashing:",
        reply_markup=phone_keyboard
    )
    await state.set_state(RegisterState.waiting_for_phone)

@dp.message(RegisterState.waiting_for_phone, F.contact)
async def get_phone(message: Message, state: FSMContext):
    phone_number = message.contact.phone_number
    user_data = await state.get_data()
    first_name = user_data.get("name")
    last_name = user_data.get("surname")
    
    student_info = {"name": first_name, "surname": last_name, "phone": phone_number}
    registered_students.append(student_info)
    
    # Ro'yxatdan to'liq o'tganidan KEYINGINA ushbu tugmalarni chiqaramiz
    await message.answer(
        "🎉 Siz muvaffaqiyatli ro'yxatdan o'tdingiz! Tez orada adminlarimiz siz bilan bog'lanishadi.\n\n"
        "Pastdagi tugmalar orqali o'quv markazimiz haqida ma'lumot olishingiz mumkin 👇",
        reply_markup=user_main_keyboard  
    )
    
    # Adminga xabar yuborish
    admin_alert_text = (
        "🔔 **Yangi talaba (New Student)!**\n\n"
        f"👤 Ismi: {first_name}\n"
        f"📋 Familiyasi: {last_name}\n"
        f"📞 Telefon: {phone_number}\n"
    )
    try:
        await bot.send_message(chat_id=ADMIN_ID, text=admin_alert_text, parse_mode="Markdown")
    except Exception as e:
        logging.error(f"Adminga xabar yuborishda xatolik: {e}")
        
    await state.clear()


# ==================== ODDIY USER TUGMALARI ISHLOVCHILARI (FAQAT TO'LIQ RO'YXATDAN O'TGANLAR UCHUN) ====================

# StateFilter(None) qo'shildi — Foydalanuvchi FSM holatida bo'lsa (ro'yxatdan o'tayotgan bo'lsa) bu tugmalar aslo javob bermaydi!
@dp.message(F.text == "📚 Mavjud kurslar", StateFilter(None), F.from_user.id != ADMIN_ID)
async def show_courses(message: Message):
    courses_text = (
        "📚 **LinguaPro o'quv markazidagi mavjud kurslar:**\n\n"
        "🇬🇧 **General English** (Elementary - Advanced)\n"
        "🦅 **IELTS** (Sertifikatga yo'naltirilgan intensiv guruhlar)\n"
        "🇺🇿 **CEFR**\n"
        "✨ *Darslar tajribali va sertifikatlangan o'qituvchilar tomonidan olib boriladi!*"
    )
    await message.answer(courses_text, parse_mode="Markdown")

@dp.message(F.text == "📞 Biz bilan bog'lanish", StateFilter(None), F.from_user.id != ADMIN_ID)
async def contact_us(message: Message):
    contact_text = (
        "📞 **LinguaPro**\n\n"
        "📍 **Manzil:** Qashqadaryo v , Qarshi sh , ...\n\n"
        "🌍 **Web-saty mazil** : \n\n"
        "https://linguapro.servequake.com/"
    )
    await message.answer(contact_text, parse_mode="Markdown")


# Telefon o'rniga adashib boshqa xabar yuborilgandagi himoya
@dp.message(RegisterState.waiting_for_phone)
async def phone_error(message: Message):
    await message.answer("⚠️ Iltimos, pastdagi '📱 Kontaktni ulashish' tugmasini bosing!")

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())