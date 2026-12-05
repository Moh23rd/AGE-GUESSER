# Age Guess

A small installable web app (PWA). Take a selfie and it guesses how old you look. Everything runs in the browser, and photos are never uploaded.

## Run it locally
The camera only works on `https://` or `localhost`.

    python3 -m http.server 8000
    # open http://localhost:8000

## How it works
- Face detection and age estimation use [face-api.js](https://github.com/vladmandic/face-api) (tiny face detector + age/gender net), loaded from jsDelivr on first run.
- `sw.js` caches the app and those files, so it opens offline after the first load.
- To self-host everything, put `face-api.js` in `vendor/` and the model files in `vendor/model/`. The app tries `vendor/` first.
- Icons are drawn by `tools/make_icons.py` (needs Pillow).

## Good to know
Age estimation is rough, typically within a few years either way, and it is for fun only. Good light and a straight-on face help.
