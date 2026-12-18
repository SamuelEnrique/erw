"""Print a kept HTML page's visible text after the site menu, and every passage naming data centers, large load or a MW
or GW figure. python runs/c940/parte/page_text.py <file> [chars]"""
import html, re, sys
t = open(sys.argv[1], encoding="utf-8", errors="replace").read()
t = re.sub(r"(?s)<script.*?</script>|<style.*?</style>", "", t)
t = html.unescape(re.sub(r"<[^>]+>", " ", t))
t = re.sub(r"[\u200b-\u200d\ufeff]", "", re.sub(r"\s+", " ", t))
i = t.find("Utility Services ")
i = t.find("Utility Services ", i + 1) if i >= 0 else -1
body = t[i + 17:] if i > 0 else t
print(body[:int(sys.argv[2]) if len(sys.argv) > 2 else 3000])
for m in re.finditer(r"[^.]{0,200}(?:data cent|large load|megawatt|\bMW\b|gigawatt|\bGW\b)[^.]{0,200}", body, re.I):
    print(">>", m.group(0))
