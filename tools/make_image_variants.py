"""Make the 640px-wide copies used in srcset for phones and normal screens.

    python tools/make_image_variants.py

Creates <name>-640.webp next to every service and blog photo, the founder portrait and the homepage client
screenshot, unless the copy is already newer than the original. Needs Pillow (pip install pillow).
Run it after replacing any of those photos, then rebuild the service pages.
"""
import glob
import os

from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SOURCES = (glob.glob(os.path.join(ROOT, "assets/images/services/*.webp"))
           + glob.glob(os.path.join(ROOT, "assets/images/blog/*.webp"))
           + [os.path.join(ROOT, "assets/images/founder/abeer-founder.webp"),
              os.path.join(ROOT, "assets/images/portfolio/client-sales-90-days.webp")])


def main():
    made = 0
    for src in SOURCES:
        if src.endswith("-640.webp"):
            continue
        out = src[:-5] + "-640.webp"
        if os.path.exists(out) and os.path.getmtime(out) >= os.path.getmtime(src):
            continue
        im = Image.open(src)
        w, h = im.size
        im.resize((640, round(h * 640 / w)), Image.LANCZOS).save(out, "WEBP", quality=80, method=6)
        made += 1
        print("made", os.path.relpath(out, ROOT))
    print(f"{made} copies made")


if __name__ == "__main__":
    main()
