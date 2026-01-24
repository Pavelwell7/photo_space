import requests
import os
from urllib.parse import urlparse, unquote
from environs import Env

def get_image_extension(url):
    parsed_url = urlparse(url)
    path = unquote(parsed_url.path)
    filename = os.path.basename(path)

    if '.' in filename:
        _, extension = os.path.splitext(filename)
        if extension:
            return extension.lower()

    return '.jpg'


def download_image(url, path):
    env = Env()
    env.read_env()
    headers = {'User-Agent': 'Mozilla/5.0'}
    token = env('SPACE_TOKEN', 'DEMO_KEY')
    query_params = {'api_key': token}

    try:
        extension = get_image_extension(url)
    except (ValueError, AttributeError, TypeError) as e:
        print(f"Ошибка при обработке URL {url}: {e}")
        extension = '.jpg'

    if not any(path.endswith(ext) for ext in ['.jpg', '.png', '.gif', '.jpeg']):
        path = f"{path}{extension}"
    response = requests.get(url, headers=headers, params = )
    response.raise_for_status()

    with open(path, 'wb') as file:
        file.write(response.content)
    print(f"Сохранено: {os.path.basename(path)}")



