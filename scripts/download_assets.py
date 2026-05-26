#!/usr/bin/env python3
"""Download site assets into the local assets/ folder.

Run:
  python scripts/download_assets.py

This will create `assets/` and save images used by the scaffold.
"""
import os
from urllib.request import urlretrieve

ROOT = os.path.join(os.path.dirname(__file__), '..')
ASSETS_DIR = os.path.join(ROOT, 'assets')

ASSETS = {
    'logo.png': 'https://www.vayomeie.com/assets/img/logo/vayomeie_small_logo_HD.png',
    'product-a1.jpg': 'https://www.vayomeie.com/assets/img/products/6a0c7140a18d2-img9464-cmpr.jpg',
    'product-a1-2.jpg': 'https://www.vayomeie.com/assets/img/products/6a0c713fbb8b1-img9472-cmpr.jpg',
    'product-a1-3.jpg': 'https://www.vayomeie.com/assets/img/products/6a0c713f54fe4-img9474-cmpr.jpg',
    'product-h1.jpg': 'https://www.vayomeie.com/assets/img/products/6a02b8395d970-dsc09098.jpg',
    'product-h1-2.jpg': 'https://www.vayomeie.com/assets/img/products/6a02b9a8b9946-dsc09085.jpg',
    'product-h1-3.jpg': 'https://www.vayomeie.com/assets/img/products/6a02ba37312f7-dsc09106.jpg',
    'product-v1.jpg': 'https://www.vayomeie.com/assets/img/products/6a02bd594c27c-dsc09060.jpg',
    'product-v1-2.jpg': 'https://www.vayomeie.com/assets/img/products/6a008c5c2cc0b-dsc09082.jpg',
    'product-v1-3.jpg': 'https://www.vayomeie.com/assets/img/products/6a008c4730fd9-dsc09068.jpg',
}


def ensure_dir(path):
    os.makedirs(path, exist_ok=True)


def download_all():
    ensure_dir(ASSETS_DIR)
    for name, url in ASSETS.items():
        dest = os.path.join(ASSETS_DIR, name)
        if os.path.exists(dest):
            print(f'Skipping existing {name}')
            continue
        print(f'Downloading {name}...')
        try:
            urlretrieve(url, dest)
            print(f'  Saved {dest}')
        except Exception as e:
            print(f'  Failed to download {url}: {e}')


if __name__ == '__main__':
    download_all()
