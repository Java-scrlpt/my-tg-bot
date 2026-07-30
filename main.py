import os
import logging
import telebot
from telebot import types

# Бот теперь берет токен из скрытых настроек сервера
BOT_TOKEN = os.environ.get("8929806466:AAHrcGcfVwFqgl1Q9cH93b22Ku6MPjQAPRQ")
ADMIN_ID = 5066464345 # Здесь оставьте ваш реальный ID из @userinfobot


bot = telebot.TeleBot(BOT_TOKEN)
logging.basicConfig(level=logging.INFO)

user_data = {}

# --- БЛОК КЛАВИАТУР (МЕНЮ) ---

def get_main_menu():
    markup = types.InlineKeyboardMarkup()
    markup.add(types.InlineKeyboardButton(text="💸 Кнопка бабла", callback_data="get_money"))
    markup.add(types.InlineKeyboardButton(text="💀 Смерть в нищите", callback_data="get_poverty"))
    # Исправленная безопасная ссылка на ваш профиль
    markup.add(types.InlineKeyboardButton(text="👨‍💻 Поддержка / Связь", url="tg://resolve?domain=BOP_155"))
    return markup

def get_read_more_menu():
    markup = types.InlineKeyboardMarkup()
    markup.add(types.InlineKeyboardButton(text="📖 Читать далее", callback_data="read_more"))
    markup.add(types.InlineKeyboardButton(text="🔙 Назад в меню", callback_data="go_to_start"))
    return markup

def get_fork_menu():
    markup = types.InlineKeyboardMarkup()
    markup.add(types.InlineKeyboardButton(text="👨‍💻 Учиться", callback_data="choice_study"))
    markup.add(types.InlineKeyboardButton(text="🏃‍♂️ Уйти после 9", callback_data="choice_leave"))
    markup.add(types.InlineKeyboardButton(text="🔙 Назад", callback_data="get_money"))
    return markup

def get_action_menu(path_type):
    markup = types.InlineKeyboardMarkup()
    markup.add(types.InlineKeyboardButton(text="🚀 Начать зарабатывать", callback_data=f"start_reg_{path_type}"))
    markup.add(types.InlineKeyboardButton(text="🔙 Назад", callback_data="read_more"))
    return markup

def get_final_menu():
    markup = types.InlineKeyboardMarkup()
    markup.add(types.InlineKeyboardButton(text="🔙 Назад в меню", callback_data="go_to_start"))
    # Исправленная безопасная ссылка на ваш профиль в конце анкеты
    markup.add(types.InlineKeyboardButton(text="💬 Написать создателю", url="tg://resolve?domain=BOP_155"))
    return markup


# --- ОБРАБОТКА НАЖАТИЙ НА КНОПКИ ---

@bot.callback_query_handler(func=lambda call: True)
def callback_inline(call):
    chat_id = call.message.chat.id
    message_id = call.message.message_id

    if not call.data.startswith("start_reg_"):
        try:
            bot.delete_message(chat_id=chat_id, message_id=message_id)
        except Exception:
            pass

    if call.data == "go_to_start":
        welcome_text = "Hello! If you know you know... Выбирай свой путь:"
        bot.send_message(chat_id=chat_id, text=welcome_text, reply_markup=get_main_menu())

    elif call.data == "get_money":
        money_text = (
            "💰 План на бабло активирован!\n\n"
            "Инструкция по легальному заработку:\n"
            "1. Дописываем этого бота до идеала.\n"
            "2. Выкладываем его на бесплатный хостинг.\n"
            "3. Показываем потенциальным клиентам как пример работы.\n"
            "4. Забираем с первого заказа свои 5 000 - 10 000 рублей."
        )
        bot.send_message(chat_id=chat_id, text=money_text, reply_markup=get_read_more_menu())
        
    elif call.data == "get_poverty":
        poverty_text = (
            "🕳️ Выбор сделан...\n\n"
            "Ты закрыл код, забросил обучение, пошел листать ТикТок и остался без копейки в кармане, пока другие новички забирают заказы на фрилансе.\n\n"
            "Пока не поздно, вернись на правильный путь!"
        )
        bot.send_message(chat_id=chat_id, text=poverty_text, reply_markup=get_main_menu())

    elif call.data == "read_more":
        fork_text = (
            "⚡ Уровень повышен. Входим в реальную игру...\n\n"
            "Бабло не падает с неба просто так, его платят за решение конкретных задач. Но у каждого свой темп и свои условия на старте.\n\n"
            "Сейчас тебе нужно принять стратегическое решение, от которого зависит, как именно ты построишь свою карьеру на разработке ботов. Выбирай свой вариант, только честно:"
        )
        bot.send_message(chat_id=chat_id, text=fork_text, reply_markup=get_fork_menu())

    elif call.data == "choice_study":
        study_text = (
            "📚 Выбор: Учиться\n\n"
            "Отличное решение. Ты системно изучаешь Python, создаешь сложные базы данных, осваиваешь ИИ-технологии. С каждым месяцем твои боты становятся дороже. Через год ты берешь за одного бота от 30 000 рублей и работаешь на себя из любой точки мира."
        )
        bot.send_message(chat_id=chat_id, text=study_text, reply_markup=get_action_menu("study"))

    elif call.data == "choice_leave":
        leave_text = (
            "🏃‍♂️ Выбор: Уйти после 9\n\n"
            "Смелый шаг. Свободного времени вагон, но и ответственности больше. Придется пахать на фриланс-биржах каждый день, собирать ботов на конструкторах и писать холодные предложения бизнесу. Если не сбавишь темп — заработаешь первые серьезные деньги быстрее, чем одноклассники сдадут ЕГЭ."
        )
        bot.send_message(chat_id=chat_id, text=leave_text, reply_markup=get_action_menu("leave"))

    elif call.data.startswith("start_reg_"):
        path_chosen = "Академический (Учеба)" if "study" in call.data else "Экстремальный (После 9 класса)"
        user_data[chat_id] = {"path": path_chosen}
        
        bot.edit_message_text(
            chat_id=chat_id, 
            message_id=message_id, 
            text="✍️ Отлично! Начнем подготовку.\n\nНапиши, как тебя зовут? (Отправь имя обычным текстовым сообщением)"
        )
        bot.register_next_step_handler_by_chat_id(chat_id, process_name_step)


# --- БЛОК СБОРА ДАННЫХ (АНКЕТА) ---

def process_name_step(message):
    chat_id = message.chat.id
    user_name = message.text

    if user_name.startswith('/'):
        bot.send_message(chat_id, "Ошибка. Введите ваше имя обычным текстом:")
        bot.register_next_step_handler_by_chat_id(chat_id, process_name_step)
        return

    user_data[chat_id]["name"] = user_name
    bot.send_message(chat_id, "📱 Отлично! Теперь напиши свой актуальный номер телефона или подтверди свой Telegram-никнейм:")
    bot.register_next_step_handler_by_chat_id(chat_id, process_contact_step)

def process_contact_step(message):
    chat_id = message.chat.id
    user_contact = message.text
    
    user_data[chat_id]["contact"] = user_contact
    user_username = message.from_user.username or "Не указан"
    
    report_to_admin = (
        "🔔 НОВАЯ ЗАЯВКА В БОТЕ!\n\n"
        f"👤 Имя: {user_data[chat_id]['name']}\n"
        f"🛣️ Выбранный путь: {user_data[chat_id]['path']}\n"
        f"📞 Контакт для связи: {user_data[chat_id]['contact']}\n"
        f"💬 Профиль пользователя: @{user_username}\n"
        f"🆔 ID пользователя: {chat_id}"
    )
    
    try:
        bot.send_message(chat_id=ADMIN_ID, text=report_to_admin)
    except Exception as e:
        logging.error(f"Не удалось отправить отчет админу: {e}")

    final_text = (
        "🎉 Поздравляем! Данные успешно отправлены.\n\n"
        "Твой личный куратор уже получил уведомление в админ-панель. Он свяжется с тобой в ближайшее время для передачи первых заказов и обучающих материалов!\n\n"
        "Ты сделал первый легальный шаг к заработку."
    )
    bot.send_message(chat_id=chat_id, text=final_text, reply_markup=get_final_menu())


# --- ОБРАБОТКА ТЕКСТОВОЙ КОМАНДЫ /START ---

@bot.message_handler(commands=['start'])
def start_message(message):
    welcome_text = "Hello! If you know you know... Выбирай свой путь:"
    bot.send_message(chat_id=message.chat.id, text=welcome_text, reply_markup=get_main_menu())

if __name__ == "__main__":
    print("=== БОТ СВЯЗАЛСЯ С СЕРВЕРОМ И УСПЕШНО ЗАПУЩЕН ===")
    bot.infinity_polling()
