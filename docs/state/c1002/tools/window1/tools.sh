cd /c/Users/lossa/Documents/erw-c1002; export MSYS_NO_PATHCONV=1; mkdir -p runs/c1002/tl
for q in $(ls site/app/design/look | grep -v tsx); do [ -f site/app/design/look/$q/page.tsx ] || continue
 for i in $(seq 1 45); do mkdir runs/c1002/chrome.lock 2>/dev/null && break; sleep 2; done
 curl -s -b runs/c1002/jar.txt --max-time 100 -o /dev/null -w "$q %{http_code} " http://localhost:3902/design/look/$q
 timeout 100 node runs/c1002/film.mjs --page /design/look/$q --hash "" --name $q --out runs/c1002/tl --max 9000 | cut -c1-240; rmdir runs/c1002/chrome.lock
done
