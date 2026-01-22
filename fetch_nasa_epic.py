import os
import requests
from datetime import datetime
from environs import Env
from space_images_download import download_images


def fetch_epic_images(token):

    os.makedirs('images', exist_ok=True)
    try:
        response = requests.get(
            'https://api.nasa.gov/EPIC/api/natural/images',
            params={'api_key': token}
        )
        response.raise_for_status()
    except requests.exceptions.RequestException as e:
        print(f'Ошибка при запросе к NASA API: {e}')
        return

    try:
        epic_images = response.json()
    except ValueError as e:
        print(f'Ошибка при разборе JSON: {e}')
        return

    last_ten_images = 10
    for item in epic_images[:last_ten_images]:
        image_name = item['image']
        date_str = item['date']

        try:
            date_part = date_str.split(' ')[0]
            date_obj = datetime.fromisoformat(date_part)
            formatted_date = date_obj.strftime('%Y/%m/%d')
        except (ValueError, IndexError, AttributeError) as e:
            print(f'Ошибка при обработке даты {date_str}: {e}')
            continue

        base_url = (
            f'https://api.nasa.gov/EPIC/archive/natural/'
            f'{formatted_date}/png/{image_name}.png'
        )
        query_params = {'api_key': token}
        response = requests.get(base_url, params=query_params)
        actual_url = response.url
        try:
            download_images(actual_url, f'images/epic_{image_name}.png')
        except requests.exceptions.HTTPError as e:
            if e.response.status_code == 503:
                print(f'Ошибка 503 при загрузке {image_name}: сервер перегружен')

def main():
    env = Env()
    env.read_env()
    token = env('SPACE_TOKEN', 'DEMO_KEY')
    fetch_epic_images(token)


if __name__ == '__main__':
    main()