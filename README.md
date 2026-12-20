# bosogram.com

Source of [bosogram.com](https://bosogram.com) and the Bosogram icon. Bosogram is a free, unofficial Telegram client for Mac with scrollbars that stay on screen. Made by [BOSO](https://boso.com). Dedicated to cats.

- `site/` is a static site in English and Russian. All words are in `site/text.py`. Build it with `python3 site/build.py`; the result goes to `site/dist`.
- `brand/` holds the cat. `brand/cat.py` draws the icon and wordmark (needs `fonttools`), `brand/export.sh` makes all sizes (needs Chrome and macOS).

The code is under the [GNU GPL v2](LICENSE). The Geologica font is under the SIL Open Font License, see `brand/fonts`. If you publish a fork, please give it your own name and icon.
