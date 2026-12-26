# deploy.sh: puts malad/site on mumbai3d.pages.dev and on its twin address b.mumbai3d.pages.dev (same project; the next area is built there, see shell.html). Sign-in kept apart in malad/work/wr/cfg. Only files that changed are uploaded
cd "$(dirname "$0")/../work/wr"; export XDG_CONFIG_HOME=$PWD/cfg WRANGLER_SEND_METRICS=false WRANGLER_HIDE_BANNER=true
for b in b main; do npx --no-install wrangler pages deploy ../../site --project-name mumbai3d --branch $b --commit-dirty=true --commit-message "update" 2>&1 | grep -v "^$" | tail -3; done
