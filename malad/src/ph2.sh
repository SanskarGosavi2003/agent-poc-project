export NODE_PATH=$(npm root -g) BARE=1
timeout ${T:-110} node shot.js "$1" ${2:-960x540} 2>&1 | tail -4
