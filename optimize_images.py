"""Optimize images for web: resize + convert to WebP.

Run from project root:  py -3 optimize_images.py

- product images -> max 800px on the long side
- first-photo.jfif (hero) -> max 1600px
- output: same basename with .webp next to the original
- originals are NOT deleted by this script (delete manually after verifying)
"""

import os
from PIL import Image

IMAGE_DIR = os.path.join('static', 'images')
MAX_SIZE = 800
HERO_MAX_SIZE = 1600
HERO_FILE = 'first-photo.jfif'
QUALITY = 80

IMG_EXTS = {'.jpg', '.jpeg', '.jfif', '.png', '.webp'}


def optimize(path):
    img = Image.open(path)
    if img.mode in ('RGBA', 'LA', 'P'):
        img = img.convert('RGBA')
    else:
        img = img.convert('RGB')

    max_size = HERO_MAX_SIZE if os.path.basename(path).lower() == HERO_FILE else MAX_SIZE
    img.thumbnail((max_size, max_size), Image.LANCZOS)

    out = os.path.splitext(path)[0] + '.webp'
    img.save(out, 'WEBP', quality=QUALITY, method=6)
    return out


def main():
    total_before = total_after = 0
    for name in sorted(os.listdir(IMAGE_DIR)):
        path = os.path.join(IMAGE_DIR, name)
        if not os.path.isfile(path) or os.path.splitext(name)[1].lower() not in IMG_EXTS:
            continue
        if name.lower().endswith('.webp'):
            continue

        before = os.path.getsize(path)
        out = optimize(path)
        after = os.path.getsize(out)
        total_before += before
        total_after += after
        print(f"{name}: {before // 1024} KB -> {os.path.basename(out)} {after // 1024} KB")

    print(f"\nTotal: {total_before / 1e6:.1f} MB -> {total_after / 1e6:.1f} MB")


if __name__ == '__main__':
    main()
