import telegram
import argparse
import os
import time
import random
from environs import Env


def get_photo_paths(directory):

    return [os.path.join(directory, file) for file in os.listdir(directory)]


def publish_photos(hours, tg_chat_id, bot, directory):
    hour = 3600
    delay = hour * hours

    while True:
        photos = get_photo_paths(directory)
        random.shuffle(photos)

        for photo_path in photos:
            with open(photo_path, 'rb') as image:
                bot.sendPhoto(photo=image, chat_id=tg_chat_id)
            time.sleep(delay)


def main():

    env = Env()
    env.read_env()
    tg_token = env('TG_TOKEN')
    tg_chat_id = env('TG_CHAT_ID')
    bot = telegram.Bot(tg_token)
    directory = env('DIRECTORY')

    parser = argparse.ArgumentParser(
        description='''
            Автоматически публикует фотографии из указанной директории 
            в Telegram-канал с заданным интервалом.
        '''
    )
    parser.add_argument(
        '--h',
        type=float,
        default=4,
        help='Периодичность публикации в часах (по умолчанию: 4 часа)'
    )
    args = parser.parse_args()
    publish_photos(args.h, tg_chat_id, bot, directory)


if __name__ == '__main__':
    main()

