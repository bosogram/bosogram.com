# bosogram.com

Source of [bosogram.com](https://bosogram.com) and the Bosogram icon. Bosogram is a free, unofficial Telegram client for Mac with scrollbars that stay on screen. Made by [BOSO](https://boso.com). Dedicated to three beloved cats.

- `site/` is a static site in 20 languages. English and Russian are in `site/text.py`, the other 18 in `site/lang/`. `python3 site/check_lang.py` checks every translation against the English. Build the site with `python3 site/build.py`; the result goes to `site/dist`.
- `brand/` holds the cat. `brand/cat.py` draws the icon and wordmark (needs `fonttools`), `brand/export.sh` makes all sizes (needs Chrome and macOS).

The code is under the [GNU GPL v2](LICENSE). The Geologica font is under the SIL Open Font License, see `brand/fonts`. If you publish a fork, please give it your own name and icon.
