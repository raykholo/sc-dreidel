#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p .lane docs scripts
CLI=${SOLIDCRAFT_CLI:-/var/home/ray/.local/bin/solidcraft-cli}
export XDG_CACHE_HOME="$PWD/.lane/cache" XDG_CONFIG_HOME="$PWD/.lane/config" XDG_DATA_HOME="$PWD/.lane/data"
# 1. Measure: raised letters at the font's own placement, find each letter's box.
python3 build.py
"$CLI" run scripts/dreidel.json --save .lane/measure.sc --quiet
"$CLI" export-snapshot .lane/measure.sc --out .lane/exchange.json --tolerance 0.068
python3 centre.py
# 2. Engrave the centred letters, find their faces, colour them.
python3 build.py --letters-at
"$CLI" run scripts/dreidel.json --save .lane/pass1.sc --quiet
"$CLI" exec --in .lane/pass1.sc model.faces '{"body":"Dreidel"}' > .lane/faces.json
python3 build.py --letters-at --colour
"$CLI" run scripts/dreidel.json --save dreidel.sc --quiet
"$CLI" eval dreidel.sc --json-out .lane/eval.json --quiet
"$CLI" exec --in dreidel.sc model.faces '{"body":"Dreidel"}' > .lane/faces.json
"$CLI" export-snapshot dreidel.sc --out .lane/exchange.json --tolerance 0.068
python3 check.py
for view in iso front top; do
 "$CLI" snapshot dreidel.sc --out "docs/$view.png" --view "$view" --width 900 --height 900 --no-grid --no-axes
done
python3 render_dark.py
