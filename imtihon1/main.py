import asyncio
from aiogram import Bot, Dispatcher, F
from aiogram.types import (
    Message, CallbackQuery,
    InlineKeyboardMarkup, InlineKeyboardButton,
    ReplyKeyboardMarkup, ReplyKeyboardRemove, KeyboardButton
)
from aiogram.filters import CommandStart
from aiogram.fsm.state import State, StatesGroup
from aiogram.fsm.context import FSMContext
from aiogram.fsm.storage.memory import MemoryStorage

TOKEN = "8494085276:AAGUR7jyZ1JFmVQbe9ASoEUcbjui0JMwXOk"

bot = Bot(token=TOKEN)
dp = Dispatcher(storage=MemoryStorage())



royxatdan_otish = InlineKeyboardMarkup(
    inline_keyboard=[
        [InlineKeyboardButton(text="📝 Ro'yxatdan o'tish", callback_data="royxat")]
    ]
)

kino_janri = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="😂 Komediya"), KeyboardButton(text="🕵️ Detektiv")],
        [KeyboardButton(text="🛸 Fantastika"), KeyboardButton(text="💥 Jangari")],
        [KeyboardButton(text="😱 Qo'rqinchili (Horror)")]
    ],
    resize_keyboard=True
)

boshqa_kinolar = InlineKeyboardMarkup(
    inline_keyboard=[
        [InlineKeyboardButton(text="🎯 Tavsiya qilingan kinolar", callback_data="boshqa")]
    ]
)

tavsiya_beradigan_kinolar = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="🔥 Top 5 kinolar")],
        [KeyboardButton(text="🎯 Biz tavsiya beradigan kinolar")],
        [KeyboardButton(text="🧸 Multfilmlar")]
    ],
    resize_keyboard=True
)


class Register(StatesGroup):
    name = State()
    surename = State()
    age = State()
    number = State()
    qiziqish = State()

class Kino(StatesGroup):
    kino_ismi = State()
    yili = State()



@dp.message(CommandStart())
async def start(msg: Message):
    await msg.answer(
        f"👋 Assalomu alaykum, {msg.from_user.full_name}!\n\n"
        "🎬 *Kichik kino bazasi* botiga xush kelibsiz!\n"
        "Davom etish uchun ro'yxatdan o'ting 👇",
        reply_markup=royxatdan_otish,
        parse_mode="Markdown"
    )



@dp.callback_query(F.data == "royxat")
async def royxat(call: CallbackQuery, state: FSMContext):
    await call.message.answer("✍️ Ismingizni kiriting:")
    await state.set_state(Register.name)
    await call.answer()

@dp.message(Register.name)
async def name(msg: Message, state: FSMContext):
    await state.update_data(name=msg.text)
    await msg.answer("✍️ Familyangizni kiriting:")
    await state.set_state(Register.surename)

@dp.message(Register.surename)
async def surename(msg: Message, state: FSMContext):
    await state.update_data(surename=msg.text)
    await msg.answer("🎂 Yoshingizni kiriting:")
    await state.set_state(Register.age)

@dp.message(Register.age)
async def age(msg: Message, state: FSMContext):
    await state.update_data(age=msg.text)
    await msg.answer("📱 Telefon raqamingizni kiriting:")
    await state.set_state(Register.number)

@dp.message(Register.number)
async def number(msg: Message, state: FSMContext):
    await state.update_data(number=msg.text)
    await msg.answer("🎬 Qanday kino yoki multfilmlarni yoqtirasiz?")
    await state.set_state(Register.qiziqish)

@dp.message(Register.qiziqish)
async def qiziqish(msg: Message, state: FSMContext):
    await state.update_data(qiziqish=msg.text)
    await msg.answer(
        "👏 Muvaffaqiyatli ro'yxatdan o'tdingiz!\n\n"
        "🎥 Endi kino janrini tanlang 👇",
        reply_markup=kino_janri
    )
    await state.clear()



kino_janrlari = [
    "😂 Komediya",
    "🕵️ Detektiv",
    "🛸 Fantastika",
    "💥 Jangari",
    "😱 Qo'rqinchili (Horror)"
]

@dp.message(F.text.in_(kino_janrlari))
async def janr(msg: Message, state: FSMContext):
    await msg.answer(
        "🔍 Zo‘r tanlov!\n"
        "Endi izlayotgan kinoyingiz nomini yozing 👇",
        reply_markup=ReplyKeyboardRemove()
    )
    await msg.answer(
        "Yoki 🎯 biz tavsiya qiladigan kinolarni ko‘ring:",
        reply_markup=boshqa_kinolar
    )
    await state.set_state(Kino.kino_ismi)



@dp.callback_query(F.data == "boshqa")
async def boshqa(call: CallbackQuery):
    await call.message.answer(
        "🎬 Quyidagi bo‘limlardan birini tanlang 👇",
        reply_markup=tavsiya_beradigan_kinolar
    )
    await call.answer()

@dp.message(F.text == "🔥 Top 5 kinolar")
async def top5(msg: Message):
    await msg.answer(
        "🔥 *TOP 5 ENG MASHHUR KINOLAR*\n\n"
        "🎬 Avatar (2009)\n"
        "🎬 Avengers: Endgame\n"
        "🎬 Titanic\n"
        "🎬 The Dark Knight\n"
        "🎬 Jurassic World",
        parse_mode="Markdown"
    )

@dp.message(F.text == "🎯 Biz tavsiya beradigan kinolar")
async def tavsiya(msg: Message):
    await msg.answer(
        "🎯 *BIZ TAVSIYA QILAMIZ*\n\n"
        "⭐ Interstellar\n"
        "⭐ Inception\n"
        "⭐ Gladiator\n"
        "⭐ Joker\n"
        "⭐ Forrest Gump",
        parse_mode="Markdown"
    )

@dp.message(F.text == "🧸 Multfilmlar")
async def multfilm(msg: Message):
    await msg.answer(
        "🧸 *ENG ZO‘R MULTFILMLAR*\n\n"
        "🐯 Lion King\n"
        "🤖 Toy Story\n"
        "🐼 Kung Fu Panda\n"
        "🎈 Up\n"
        "🐠 Finding Nemo",
        parse_mode="Markdown"
    )



@dp.message(Kino.kino_ismi)
async def kino_ismi(msg: Message, state: FSMContext):
    await state.update_data(kino_ismi=msg.text)
    await msg.answer("📅 Kinoning chiqqan yilini ham yozing:")
    await state.set_state(Kino.yili)

@dp.message(Kino.yili)
async def kino_yili(msg: Message, state: FSMContext):
    await state.update_data(yili=msg.text)
    await msg.answer(
        "⏳ Rahmat!\n"
        "Kinoyingizni qidiryapmiz...\n"
        "Topilsa albatta xabar beramiz 😊"
    )
    await state.clear()



async def main():
    print("🤖 Bot ishga tushdi...")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())