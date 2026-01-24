import os
import requests
import argparse
from space_images_download import download_image


def fetch_spacex_last_launch(launch_id):

    os.makedirs("images", exist_ok=True)
    response = requests.get(f'https://api.spacexdata.com/v5/launches/{launch_id}')
    response.raise_for_status()
    launch_data = response.json()
    links = launch_data.get('links', {}).get('flickr', {}).get('original', [])

    for i, link in enumerate(links, 1):
        download_image(link, f'images/space_photo_{i}')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(
        description='''
            Скачивает фотографии запуска SpaceX по указанному ID.
            Если ID не указан, скачивает фотографии последнего запуска.
        '''
    )
    parser.add_argument(
        '--id',
        help='''
            ID запуска SpaceX (например: "5eb87d46ffd86e000604b388").
            Если не указан, используется последний запуск.
        ''',
        default='latest'
    )
    args = parser.parse_args()

    fetch_spacex_last_launch(args.id)
