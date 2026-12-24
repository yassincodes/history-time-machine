#!/bin/bash
# chat flow in several cities at once
for a in "390 780 Rome 120" "1280 800 Tenochtitlan 1519" "360 640 Timbuktu 1450" "800 390 Kyoto 1650";do set -- $a; (timeout 75 xvfb-run -a -s "-screen 0 1280x1024x24" node chat1.js $a 2>&1 | grep -E "inside|folk|meet|talk open|errors|closed|numbers" | cut -c1-260 | sed "s/^/$3: /")& done; wait
