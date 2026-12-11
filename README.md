# Dreidel

A four-sided wooden dreidel with a turned handle, a rounded point, and the Hebrew letters נ ג ה ש engraved around its sides, each centred on its face. Light wood with dark, burnt letters, in one body.

| Light | Dark |
|---|---|
| ![Dreidel on a light background](docs/iso.png) | ![Dreidel on a dark background](docs/dark-iso.png) |

![The front, with נ](docs/front.png)

## Use it as your view navigator

Open `dreidel.sc`, then right-click the view navigator (or Preferences > Navigation > View navigator) > Custom, pick `Dreidel`, and choose Modeled texture for its colours.

Front carries נ (Nun), Right ג (Gimel), Back ה (Hei), and Left ש (Shin). The knob on the handle selects Top and the rounded point selects Bottom. The main body's twelve edge chamfers and eight corner chamfers provide the remaining twenty views. Glyphs face outward with their tops toward the stem.

## Files and rebuilding

`build.py` generates `scripts/dreidel.json`; `rebuild.sh` measures where the font places each letter and centres it on its face (`centre.py`), engraves the letters, colours them, saves `dreidel.sc`, measures it and generates the four images in `docs/`. It requires Python 3 and SolidCraft CLI 0.60 (`solidcraft-cli` on your path, or set `SOLIDCRAFT_CLI`). The bundled font is used by file path, with no font installation needed. Scratch output stays in `.lane/`.

`check.py` checks the exported body's triangle count at 0.068 mm chord (Normal display proxy for the 68 mm height), the navigator's thirteen-direction thinness rule (maximum ratio 5), all 26 face normals, and the letter order, that each letter is engraved, upright and centred on its face. It writes `docs/check-results.json`. Finer display quality can change the triangle count. Visual readability at small navigator sizes and actual app selection still require an app check.

The design is one body of 5,050 triangles, well under the navigator's 10,000.

## Licence

Model and scripts: MIT or Apache-2.0, at your option. See `LICENSE` and `LICENSE-APACHE`. The bundled font is Apache-2.0; see `ATTRIBUTION.md` and `fonts/NOTICE`.
