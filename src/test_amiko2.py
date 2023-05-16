# from unittest.mock import MagicMock
# from Amiko import start
# from telegram import InlineKeyboardButton, InlineKeyboardMarkup, ReplyKeyboardMarkup, ReplyKeyboardRemove, ReplyMarkup
# from telegram.ext import Updater, CommandHandler, CallbackContext, MessageHandler, Filters, ConversationHandler
# import unittest


# class TestStart(unittest.TestCase):
#     def test_start(self):
#         bot = MagicMock()
#         update = MagicMock()
#         message = MagicMock()
#         user = MagicMock()
#         user_id = 12345
#         username = 'test_user'
        
#         reply_keyboard = [['/create', '/review'], ['/update']]
#         markup = ReplyKeyboardMarkup(reply_keyboard, one_time_keyboard=False, resize_keyboard=False)
#         user.id = user_id
#         user.username = username

#         message.from_user = user
#         update.message = message

#         start(bot, update)

#         bot.message.reply_text.assert_called_with(f'Приветик, {user.first_name}, я трейд Бот Амико! Ты можешь создавать объявления или просматривать их, для этого нажми на соответствующую панель в меню, или напиши ручками "Создать" или "Просмотреть"', reply_markup=markup)

#     unittest.main()