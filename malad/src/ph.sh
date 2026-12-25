export NODE_PATH=$(npm root -g) BARE=1
timeout 170 node shot.js "$1" 1280x720 2>&1 | tail -3
