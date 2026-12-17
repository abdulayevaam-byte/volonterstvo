
import os
import telebot
from dotenv import load_dotenv
from telebot.types import ReplyKeyboardMarkup, KeyboardButton

# Завантаження налаштувань із файлу .env
load_dotenv()

# Отримання токена бота
TOKEN = os.getenv("BOT_TOKEN")

if not TOKEN:
    raise ValueError("Не знайдено токен BOT_TOKEN у файлі .env")

# Створення бота
bot = telebot.TeleBot(TOKEN)

# Головне меню
def create_menu():
    keyboard = ReplyKeyboardMarkup(resize_keyboard=True)

    keyboard.add(
        KeyboardButton("Про волонтерство"),
        KeyboardButton("Ідеї добрих справ")
    )

    keyboard.add(KeyboardButton("Меню"))

    return keyboard


# Команда /start
@bot.message_handler(commands=["start"])
def start(message):
    bot.send_message(
        message.chat.id,
        "Вітаю! 👋\n\n"
        "Я — Волонтер-Бот.\n"
        "Допоможу тобі дізнатися більше про волонтерство "
        "та знайти ідеї добрих справ.\n\n"
        "Обери потрібний розділ у меню:",
        reply_markup=create_menu()
    )


# Команда /help
@bot.message_handler(commands=["help"])
def help_command(message):
    bot.send_message(
        message.chat.id,
        "💚 Що таке волонтерство?\n\n"
        "Волонтерство — це добровільна діяльність, "
        "спрямована на допомогу іншим.\n\n"
        "Волонтери можуть допомагати людям, тваринам, "
        "громаді та навколишньому середовищу.\n\n"
        "Кожен може зробити добру справу!",
        reply_markup=create_menu()
    )


# Команда /ideas
@bot.message_handler(commands=["ideas"])
def ideas_command(message):
    bot.send_message(
        message.chat.id,
        "🌱 Ідеї добрих справ:\n\n"
        "1. Допомогти літнім людям.\n"
        "2. Долучитися до прибирання території.\n"
        "3. Допомогти притулку для тварин.\n"
        "4. Організувати збір книжок.\n"
        "5. Підтримати благодійну ініціативу.\n\n"
        "Навіть маленька добра справа має значення!",
        reply_markup=create_menu()
    )


# Обробка кнопок головного меню
@bot.message_handler(
    func=lambda message: message.text == "Меню"
)
def menu(message):
    bot.send_message(
        message.chat.id,
        "🏠 Головне меню.\nОбери потрібний розділ:",
        reply_markup=create_menu()
    )


# Кнопка «Про волонтерство»
@bot.message_handler(
    func=lambda message: message.text == "Про волонтерство"
)
def about(message):
    help_command(message)


# Кнопка «Ідеї добрих справ»
@bot.message_handler(
    func=lambda message: message.text == "Ідеї добрих справ"
)
def ideas(message):
    ideas_command(message)


# Обробка несподіваних повідомлень
@bot.message_handler(func=lambda message: True)
def unknown_message(message):
    bot.send_message(
        message.chat.id,
        "🤔 Я не зрозумів твого повідомлення.\n\n"
        "Спробуй використати команди:\n"
        "/start — головне меню\n"
        "/help — про волонтерство\n"
        "/ideas — ідеї добрих справ\n\n"
        "Натисни «Меню», щоб продовжити.",
        reply_markup=create_menu()
    )


# Запуск бота
print("Волонтер-Бот запущено!")

try:
    bot.infinity_polling()
except Exception as error:
    print("Помилка роботи бота:", error)
