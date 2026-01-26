import os
import requests
from environs import Env
from space_images_download import download_image


def fetch_nasa_apod_images(token, count = 30) :

    os.makedirs("images", exist_ok=True)
    api_url = 'https://api.nasa.gov/planetary/apod'
    params = {
        'api_key': token,
        'count': count,
    }
    response = requests.get(api_url, params=params)
    response.raise_for_status()
    apod_items = response.json()

    for index, item in enumerate(apod_items, 1):
        if item.get('media_type') != 'image':
            continue

        image_url = item.get('url')
        image_date = item.get('date', index)

        try:
            download_image(image_url, f'images/nasa_apod_{image_date}', token)
        except requests.exceptions.HTTPError as e:
            if e.response.status_code == 503:
                print(f'Ошибка 503 при загрузке {image_url}: сервер перегружен ')


def main():

    env = Env()
    env.read_env()
    token = env('SPACE_TOKEN', 'DEMO_KEY')
    fetch_nasa_apod_images(token)

if __name__ == '__main__':
    main()
