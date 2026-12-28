import sys, os, re, json, urllib.request, urllib.parse, time
raw, out = sys.argv[1], sys.argv[2]
os.makedirs(out, exist_ok=True)
names = {}
for fn in sorted(os.listdir(raw)):
    t = open(os.path.join(raw, fn), encoding='utf-8').read()
    m = re.search(r'\[\[image:([^\]|]+)', t, re.I)
    if m: names[fn[:-5]] = m.group(1).strip()
API = 'http://u6script.onionmixer.net/wiki/api.php'
def get(url):
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
    return urllib.request.urlopen(req, timeout=40).read()
files = sorted(set(names.values()))
urls = {}
for i in range(0, len(files), 40):
    chunk = files[i:i + 40]
    q = urllib.parse.urlencode({'action': 'query', 'titles': '|'.join('File:' + f for f in chunk), 'prop': 'imageinfo', 'iiprop': 'url|size', 'format': 'json'})
    j = json.loads(get(API + '?' + q))
    norm = {n['to']: n['from'] for n in j['query'].get('normalized', [])}
    for pg in j['query']['pages'].values():
        src = norm.get(pg['title'], pg['title'])[5:]
        if 'imageinfo' in pg: urls[src] = pg['imageinfo'][0]
miss = []
for f in files:
    if f not in urls: miss.append(f); continue
    dst = os.path.join(out, f)
    if not os.path.exists(dst):
        open(dst, 'wb').write(get(urls[f]['url'])); time.sleep(0.1)
json.dump({'page_to_file': names, 'info': urls}, open(os.path.join(out, 'index.json'), 'w'), ensure_ascii=False, indent=1)
print('pages with image', len(names), 'files', len(files), 'downloaded', len([f for f in files if os.path.exists(os.path.join(out, f))]), 'missing', miss)
import collections
print('dup files', [(f, c) for f, c in collections.Counter(names.values()).items() if c > 1])
