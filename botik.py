import telebot


bot = telebot.TeleBot('8874231586:AAHRf54rQ7VICaLKSGoyvgpX_CRrcD5dcXo')
@bot.message_handler(commands=['start'])
def start(message):
    bot.send_message(message.chat.id, 'Напишите здесь любой пост, для того, что бы он был опубликован в канале')

# Ловим любые входящие сообщения (текст, фото, голосовые и т.д.)
@bot.message_handler(content_types=['text', 'photo', 'voice', 'video', 'sticker'])
def forward_to_person(message):
    # Чтобы бот не пересылал сообщения самому себе, если пишет сам получатель
    if message.chat.id !=  5283743636 and message.chat.id !=  8073814169:
        bot.forward_message( 5283743636 and 8073814169, message.chat.id, message.message_id)
        bot.send_message(message.chat.id, 'Пост, пройдет модерацию и будет опубликован')

bot.infinity_polling()