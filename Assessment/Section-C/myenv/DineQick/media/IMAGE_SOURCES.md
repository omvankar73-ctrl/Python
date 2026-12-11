# FreshBite sample image sources

The locally stored sample restaurant and menu photographs were downloaded from Unsplash. Their photo IDs and the matching local filenames are listed in `myapp/management/commands/seed_restaurants.py` (`PHOTO_IDS` and `RESTAURANTS`). The files are served from Django's `/media/` path and do not depend on external image URLs at runtime.

Unsplash images are supplied under the [Unsplash License](https://unsplash.com/license).
