#!/bin/bash
# Postaví celý web, a když má angličtina vlastní doménu (tools/data/domeny.json), i anglický web do složky vedle: bash tools/vse.sh
cd "$(dirname "$0")/.." || exit 1; EN="${EN_WEB:-../web-en}"
krok() { o=$(python3 "$@" 2>&1) || { echo "!!! SPADLO: $*"; echo "$o" | tail -6; exit 1; }; }
krok tools/anglicky_web.py zpet
for t in tyden z_webu pata build build_en_home jazyky csp; do krok tools/$t.py; done
if [ -f tools/data/domeny.json ]; then krok tools/anglicky_web.py slozit "$EN"; krok tools/anglicky_web.py presmerovat; python3 tools/kontrola.py "$EN" | tail -4 | cut -c1-700; fi
python3 tools/kontrola.py | tail -4 | cut -c1-700
