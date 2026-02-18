import os
import asyncio
from aiogram import Bot, Dispatcher, types
from aiogram.filters import CommandStart
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton, FSInputFile
from dotenv import load_dotenv


load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN")
PASSWORD = os.getenv("BOT_PASSWORD")

if not BOT_TOKEN:
    raise ValueError("BOT_TOKEN not found in .env")



TOKEN = "8282297134:AAHBCt5NKNRfFmLTVk0oD57ADLJUX3n8v8Q"

bot = Bot(TOKEN)
dp = Dispatcher()

# ---------- ПАПКАЛАР ----------
if not os.path.exists("media"):
    os.mkdir("media")

for p in ["TikTok", "Instagram", "YouTube"]:
    path = os.path.join("media", p)
    if not os.path.exists(path):
        os.mkdir(path)

ALLOWED_NAMES = ["BEKA", "ERZHAN", "ADAM"]
PASSWORD = "Next"

user_data = {}

# ---------- ТЕКСТТЕР ----------
TEXTS = {
    "KG": {
        "choose_lang": "Тилди танда:",
        "choose_name": "Атыңды танда:",
        "enter_pass": "Код киргиз:",
        "menu": "Меню:",
        "choose_action": "Танда:",
        "send_media": "Фото же видео жибер",
        "no_files": "Файл жок",
        "saved": "Сакталды:",
        "back": "⬅️ Артка",
        "wrong_pass": "❌ Пароль туура эмес.",
        "send": "Жиберүү",
        "take": "Алуу",
        "all": "Баары"
    },

    "RU": {
        "choose_lang": "Выберите язык:",
        "choose_name": "Выберите имя:",
        "enter_pass": "Введите пароль:",
        "menu": "Меню:",
        "choose_action": "Выберите действие:",
        "send_media": "Отправьте фото или видео",
        "no_files": "Файлов нет",
        "saved": "Сохранено:",
        "back": "⬅️ Назад",
        "wrong_pass": "❌ Неверный пароль.",
        "send": "Отправить",
        "take": "Получить",
        "all": "Все"
    },

    "EN": {
        "choose_lang": "Choose language:",
        "choose_name": "Choose your name:",
        "enter_pass": "Enter password:",
        "menu": "Menu:",
        "choose_action": "Choose action:",
        "send_media": "Send photo or video",
        "no_files": "No files",
        "saved": "Saved:",
        "back": "⬅️ Back",
        "wrong_pass": "❌ Wrong password.",
        "send": "Send",
        "take": "Take",
        "all": "All"
    }
}

# ---------- КНОПКАЛАР ----------
def lang_kb():
    return ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="KG")],
            [KeyboardButton(text="RU")],
            [KeyboardButton(text="EN")]
        ],
        resize_keyboard=True
    )


def name_kb(lang):
    return ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="BEKA")],
            [KeyboardButton(text="ERZHAN")],
            [KeyboardButton(text="ADAM")],
            [KeyboardButton(text=TEXTS[lang]["back"])]
        ],
        resize_keyboard=True
    )


def pass_kb(lang):
    return ReplyKeyboardMarkup(
        keyboard=[[KeyboardButton(text=TEXTS[lang]["back"])]],
        resize_keyboard=True
    )


def menu_kb(lang):
    return ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="TikTok")],
            [KeyboardButton(text="Instagram")],
            [KeyboardButton(text="YouTube")],
            [KeyboardButton(text=TEXTS[lang]["all"])],
            [KeyboardButton(text=TEXTS[lang]["back"])]
        ],
        resize_keyboard=True
    )


def action_kb(lang):
    return ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text=TEXTS[lang]["send"])],
            [KeyboardButton(text=TEXTS[lang]["take"])],
            [KeyboardButton(text=TEXTS[lang]["back"])]
        ],
        resize_keyboard=True
    )

# ---------- START ----------
@dp.message(CommandStart())
async def start(msg: types.Message):

    user_data[msg.from_user.id] = {
        "step": "lang",
        "lang": "KG"
    }

    await msg.answer(
        TEXTS["KG"]["choose_lang"],
        reply_markup=lang_kb()
    )


# ---------- LANG ----------
@dp.message(lambda m: m.text in ["KG", "RU", "EN"])
async def set_lang(msg: types.Message):

    user_data[msg.from_user.id] = {
        "lang": msg.text,
        "step": "name"
    }

    await msg.answer(
        TEXTS[msg.text]["choose_name"],
        reply_markup=name_kb(msg.text)
    )


# ---------- NAME ----------
@dp.message(lambda m: m.text in ALLOWED_NAMES)
async def set_name(msg: types.Message):

    user_id = msg.from_user.id
    lang = user_data[user_id]["lang"]

    user_data[user_id]["step"] = "pass"

    await msg.answer(
        TEXTS[lang]["enter_pass"],
        reply_markup=pass_kb(lang)
    )


# ---------- PASSWORD ----------
@dp.message(lambda m: m.text == PASSWORD)
async def check_pass(msg: types.Message):

    user_id = msg.from_user.id
    lang = user_data[user_id]["lang"]

    user_data[user_id]["step"] = "menu"

    await msg.answer(
        TEXTS[lang]["menu"],
        reply_markup=menu_kb(lang)
    )


# ---------- WRONG PASSWORD ----------
@dp.message(
    lambda m: user_data.get(m.from_user.id, {}).get("step") == "pass"
    and m.text != PASSWORD
    and "⬅️" not in m.text
)
async def wrong_pass(msg: types.Message):

    user_id = msg.from_user.id
    lang = user_data[user_id]["lang"]

    await msg.answer(
        TEXTS[lang]["wrong_pass"],
        reply_markup=pass_kb(lang)
    )


# ---------- PLATFORM ----------
@dp.message(lambda m: m.text in ["TikTok", "Instagram", "YouTube", "Баары", "All", "Все"])
async def set_platform(msg: types.Message):

    user_id = msg.from_user.id
    lang = user_data[user_id]["lang"]

    user_data[user_id]["platform"] = msg.text
    user_data[user_id]["step"] = "action"

    await msg.answer(
        TEXTS[lang]["choose_action"],
        reply_markup=action_kb(lang)
    )


# ---------- SEND ----------
@dp.message(lambda m: m.text in ["Send", "Жиберүү", "Отправить"])
async def send_mode(msg: types.Message):

    user_id = msg.from_user.id
    lang = user_data[user_id]["lang"]

    user_data[user_id]["step"] = "send"

    await msg.answer(
        TEXTS[lang]["send_media"],
        reply_markup=action_kb(lang)
    )


# ---------- SAVE MEDIA (САКТОО) ----------
@dp.message(lambda m: user_data.get(m.from_user.id, {}).get("step") == "send")
async def save_media(msg: types.Message):

    user_id = msg.from_user.id
    lang = user_data[user_id]["lang"]
    platform = user_data[user_id]["platform"]

    folder = f"media/{platform}"

    num = len(os.listdir(folder)) + 1

    if msg.photo:
        path = f"{folder}/{num}.jpg"
        await bot.download(msg.photo[-1], path)

    elif msg.video:
        path = f"{folder}/{num}.mp4"
        await bot.download(msg.video, path)

    else:
        return

    await msg.answer(
        f"{TEXTS[lang]['saved']} {platform}",
        reply_markup=action_kb(lang)
    )

    user_data[user_id]["step"] = "action"


# ---------- TAKE ----------
@dp.message(lambda m: m.text in ["Take", "Алуу", "Получить"])
async def take_media(msg: types.Message):

    user_id = msg.from_user.id
    lang = user_data[user_id]["lang"]

    user_data[user_id]["step"] = "take"

    platform = user_data[user_id]["platform"]

    if platform in ["Баары", "All", "Все"]:
        folders = ["TikTok", "Instagram", "YouTube"]
    else:
        folders = [platform]

    found = False

    for p in folders:

        folder = f"media/{p}"

        for f in os.listdir(folder):

            found = True
            path = f"{folder}/{f}"

            if f.endswith(".jpg"):
                await msg.answer_photo(FSInputFile(path))

            elif f.endswith(".mp4"):
                await msg.answer_video(FSInputFile(path))

    if not found:
        await msg.answer(TEXTS[lang]["no_files"])


# ---------- BACK ----------
@dp.message(lambda m: m.text and "⬅️" in m.text)
async def go_back(msg: types.Message):

    user_id = msg.from_user.id
    data = user_data[user_id]

    step = data["step"]
    lang = data["lang"]

    if step == "name":

        data["step"] = "lang"

        await msg.answer(
            TEXTS[lang]["choose_lang"],
            reply_markup=lang_kb()
        )

    elif step == "pass":

        data["step"] = "name"

        await msg.answer(
            TEXTS[lang]["choose_name"],
            reply_markup=name_kb(lang)
        )

    elif step == "menu":

        data["step"] = "pass"

        await msg.answer(
            TEXTS[lang]["enter_pass"],
            reply_markup=pass_kb(lang)
        )

    elif step == "action":

        data["step"] = "menu"

        await msg.answer(
            TEXTS[lang]["menu"],
            reply_markup=menu_kb(lang)
        )

    elif step in ["send", "take"]:

        data["step"] = "action"

        await msg.answer(
            TEXTS[lang]["choose_action"],
            reply_markup=action_kb(lang)
        )

    else:

        data["step"] = "lang"

        await msg.answer(
            TEXTS[lang]["choose_lang"],
            reply_markup=lang_kb()
        )


# ---------- RUN ----------
async def main():
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
