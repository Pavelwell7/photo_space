# Космический Телеграм

Автоматическая публикация космических фотографий в Telegram-канал. Скрипты скачивают изображения из различных источников NASA и SpaceX, а затем публикуют их в Telegram канале с заданным интервалом.

## Установка и настройка

- Python 3.6+
- Учетная запись Telegram
- API ключ NASA 
- Telegram Bot Token
- Telegram Channel ID
- Установка зависимостей
```
pip install -r requirements.txt

```
## Как получить ключи

### NASA API ключ:

- Перейдите на [api.nasa.gov](https://api.nasa.gov/)
- Заполните форму
- На email придет ключ вида DEMO_KEY (бесплатно)

### Telegram Bot Token:

- Откройте Telegram
- Найдите бота [@BotFather](https://t.me/BotFather)
- Отправьте команду `/newbot`
- Следуйте инструкциям
- Получите токен вида: `123456789:ABCdefGHIjklMNOpqrsTUVwxyz`

### Telegram Channel ID:

- Создайте канал в Telegram
- Добавьте бота как администратора
- Получите chat_id(ссылка на канал)

## Как работают скрипты

- `space_images_download.py` - вспомогательный скрипт, который отвечает за скачивание картинок(импортируется в основные файлы)
- `fetch_spacex_images.py` - скачивает фото запусков SpaceX
```
photo_space> python fetch_spacex_images.py --id 5eb87d46ffd86e000604b388
```
- `fetch_nasa_apod.py` - скачивает Astronomy Picture of the Day (APOD) от NASA
- `fetch_nasa_epic.py` - скачивает EPIC-фото Земли от NASA
- `publish_one_photo_tg.py` - публикует указанное или случайное фото в канал
- `publish_auto_photos_tg.py` -  автоматически публикует все фото из папки в бесконечном цикле с заданным в часах интервалом
```
python publish_auto_photos_tg.py -h 5
```
## Переменные окружения

Создайте файл `.env` и положите в него следующие переменные окружения:

- `SPACE_TOKEN`- API ключ NASA 
- `TG_TOKEN` - Telegram Bot Token
- `TG_CHAT_ID` - Telegram Channel ID
- `DIRECTORY` - папка, куда будут устанавливаться ваши фотографии космоса(например, `images`)
- `PHOTO_PATH` - полный путь для конкретной картинки(например, `images\space_photo_5.jpg`)



