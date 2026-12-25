while read i p; do [ -s glb/$i.glb ] && continue
c=$(curl -sL -m 80 --max-filesize 150000000 -o tmp.glb -w '%{http_code}' https://huggingface.co/datasets/allenai/objaverse/resolve/main/$p </dev/null)
if [ "$c" = 429 ]; then echo "limited at $i"; sleep 330; continue; fi
[ "$c" = 200 ] && [ "$(head -c4 tmp.glb)" = glTF ] && mv tmp.glb glb/$i.glb || echo "skip $i $c"; sleep 4; done < dl; echo done
