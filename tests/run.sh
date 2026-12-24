#!/bin/bash
# run.sh city.js|walk.js args... : runs a test script on the working copy with a virtual screen
cd ~/w/t && SITE=${SITE:-../next2} xvfb-run -a -s "-screen 0 1280x1024x24" node "$@" 2>&1 | grep -v "THREE.WebGLRenderer: Texture" | cut -c1-600
