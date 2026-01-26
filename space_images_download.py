import requests
import os
from urllib.parse import urlparse, unquote


def get_image_extension(url):
    parsed_url = urlparse(url)
    path = unquote(parsed_url.path)
    filename = os.path.basename(path)

    if '.' in filename:
        _, extension = os.path.splitext(filename)
        if extension:
            return extension.lower()

    return '.jpg'


def download_image(url, path, token):
    headers = {'User-Agent': 'Mozilla/5.0'}

    try:
        extension = get_image_extension(url)
    except (ValueError, AttributeError, TypeError) as e:
        print(f"Ошибка при обработке URL {url}: {e}")
        extension = '.jpg'

    if not any(path.endswith(ext) for ext in ['.jpg', '.png', '.gif', '.jpeg']):
        path = f"{path}{extension}"
    query_params = {'api_key': token}
    response = requests.get(url, headers=headers, params=query_params)
    response.raise_for_status()

    with open(path, 'wb') as file:
        file.write(response.content)
    print(f"Сохранено: {os.path.basename(path)}")

