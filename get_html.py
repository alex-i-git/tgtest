
from telethon import TelegramClient
from telethon.tl.types import PeerChannel
import asyncio
import os

# Читаем параметры
with open("config.cfg", "r", encoding="utf-8") as file:
    # Читаем все строки в список
    lines = file.readlines()

params_dictionary={}
# Обрабатываем каждую строку
for line in lines:
    # Удаляем пробельные символы, включая символ новой строки '\n'
    cleaned_line = line.strip()
   
    if '=' in cleaned_line:
        key, value = cleaned_line.split('=', 1)
        params_dictionary[key] = value

api_id = params_dictionary['api_id']        # Вставьте сюда ваш api_id
api_hash = params_dictionary['api_hash']  # Вставьте сюда ваш api_hash
channel_username = params_dictionary['channel_username']  # юзернейм канала или его ID

async def main():
    client = TelegramClient('session_name', api_id, api_hash)
    await client.start()

    # Получаем объект канала
    channel = await client.get_entity(channel_username)

    # Создаём файл для записи HTML
    with open('channel_messages_'+ channel_username +'.html', 'w', encoding='utf-8') as f:
        # Записываем начальную часть HTML
        f.write('<html><head><meta charset="utf-8"><title>Сообщения канала</title></head><body>\n')
        f.write(f'<h1>Сообщения канала {channel.title}</h1>\n')

        async for message in client.iter_messages(channel, reverse=True):
            # Простой вывод текста с заменой новых строк на <br>
            text = message.message or ''
            text = text.replace('\n', '<br>')

            # Добавим дату и id сообщения для контекста
            date = message.date.strftime('%Y-%m-%d %H:%M:%S')
            msg_id = message.id

            f.write(f'<div style="margin-bottom:15px;">')
            f.write(f'<b>ID:</b> {msg_id} <b>Дата:</b> {date}<br>')
            f.write(f'{text}')
            f.write('</div>\n')

        f.write('</body></html>')

    await client.disconnect()
    print('Сохранение сообщений завершено: channel_messages.html')

if __name__ == '__main__':
    asyncio.run(main())
