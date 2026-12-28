"""Ultima Codex 의 Ultima VI NPC 문서를 내려받아 본문 텍스트만 저장한다. 사용: fetch_ultimacodex.py titles.json outdir"""
import sys, os, re, json, time, html, urllib.request, urllib.parse
titles = json.load(open(sys.argv[1], encoding='utf-8')); out = sys.argv[2]
os.makedirs(out, exist_ok=True)
ok = 0; bad = []
for t in titles:
    fn = os.path.join(out, re.sub(r'[^A-Za-z0-9_.()\'-]', '_', t.replace(' ', '_')) + '.txt')
    if os.path.exists(fn) and os.path.getsize(fn) > 200: ok += 1; continue
    url = 'https://wiki.ultimacodex.com/wiki/' + urllib.parse.quote(t.replace(' ', '_'))
    try:
        h = urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'}), timeout=40).read().decode('utf-8', 'replace')
    except Exception as e:
        bad.append((t, str(e)[:60])); continue
    m = re.search(r'<div[^>]*class="mw-parser-output"[^>]*>(.*)<div[^>]*class="printfooter"', h, re.S)
    body = m.group(1) if m else h
    body = re.sub(r'<(script|style)[^>]*>.*?</\1>', '', body, flags=re.S)
    body = re.sub(r'<(br|/p|/li|/h[1-6]|/tr|/div)[^>]*>', '\n', body)
    body = html.unescape(re.sub(r'<[^>]+>', ' ', body))
    body = re.sub(r'[ \t\xa0]+', ' ', body); body = re.sub(r'\n\s*\n+', '\n', body).strip()
    open(fn, 'w', encoding='utf-8').write('URL: ' + url + '\nTITLE: ' + t + '\n\n' + body + '\n')
    ok += 1; time.sleep(0.25)
print('saved', ok, 'failed', bad)
