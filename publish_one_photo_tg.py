import telegram
import os
import random
from environs import Env


def get_random_photo_path(directory):

    random_image = random.choice(os.listdir(directory))
    return os.path.join(directory, random_image)


def send_photo_to_telegram(photo_path, tg_chat_id, bot):

    with open(photo_path, 'rb') as image:
        bot.sendPhoto(
            photo=image,
            chat_id=tg_chat_id,
        )


def publish_one_photo_tg(tg_chat_id, bot, directory, photo_path):

    if photo_path is None:
        photo_path = get_random_photo_path(directory)

    send_photo_to_telegram(photo_path, tg_chat_id, bot)


def main():

    env = Env()
    env.read_env()
    tg_token = env('TG_TOKEN')
    tg_chat_id = env('TG_CHAT_ID')
    bot = telegram.Bot(tg_token)
    directory = env('DIRECTORY')
    photo_path = env('PHOTO_PATH', default=None)
    publish_one_photo_tg(tg_chat_id, bot, directory, photo_path)


if __name__ == '__main__':
    main()