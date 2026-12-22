# source/*.dc.html から、ブラウザで開ける閲覧用HTML（comps/・full/）を作る。
# 使い方: python build_site.py [画像の取得元フォルダ（blob id名のファイルが入った場所）]
import io, os, re, sys, shutil
R = os.path.dirname(os.path.abspath(__file__))
g = io.open(os.path.join(R, 'gen.py'), encoding='utf-8').read()
B = dict((v, k) for k, v in re.findall(r"'(\w+)':'([0-9a-f]{32})'", g))
LOCAL = {'worrybg': 'worry-woman.png', 'm1': 'mat-cerec.png', 'm2': 'mat-empress.png', 'm3': 'mat-zirconia.png', 'm4': 'mat-zircera.png', 'f3': 'feat3-after.jpg', 'f5': 'feat5-warranty.png'}
def ext(b):
    if b[:3] == b'\xff\xd8\xff': return '.jpg'
    if b[:8] == b'\x89PNG\r\n\x1a\n': return '.png'
    if b[:4] == b'RIFF' and b[8:12] == b'WEBP': return '.webp'
    if b[:3] == b'GIF': return '.gif'
    if b.lstrip()[:1] == b'<': return '.svg'
    raise SystemExit('unknown image type')
os.makedirs(os.path.join(R, 'img'), exist_ok=True)
names = {}
def name(bid):
    if bid in names: return names[bid]
    k = B[bid]
    have = [f for f in os.listdir(os.path.join(R, 'img')) if os.path.splitext(f)[0] == k]
    if k in LOCAL and os.path.exists(os.path.join(R, LOCAL[k])): src = os.path.join(R, LOCAL[k])
    elif len(sys.argv) > 1 and os.path.exists(os.path.join(sys.argv[1], bid)): src = os.path.join(sys.argv[1], bid)
    elif have: names[bid] = have[0]; return have[0]
    else: raise SystemExit('image not found: ' + k)
    d = open(src, 'rb').read(); n = k + ext(d)
    for f in have:
        if f != n: os.remove(os.path.join(R, 'img', f))
    open(os.path.join(R, 'img', n), 'wb').write(d); names[bid] = n; return n
def conv(nm):
    s = io.open(os.path.join(R, 'source', nm + '.dc.html'), encoding='utf-8').read()
    s = s.replace('<script src="./support.js"></script>\n', '').replace('<x-dc>\n', '').replace('</x-dc>\n', '').replace('<helmet>\n', '').replace('</helmet>\n', '')
    s = re.sub(r'<script type="text/x-dc".*?</script>\n?', '', s, flags=re.S)
    s = s.replace('<meta charset="utf-8">', '<meta charset="utf-8">\n<meta name="viewport" content="width=1440">\n<meta name="robots" content="noindex, nofollow">', 1)
    return re.sub(r'/_blob/([0-9a-f]{32})', lambda m: '../img/' + name(m.group(1)), s)
os.makedirs(os.path.join(R, 'comps'), exist_ok=True); os.makedirs(os.path.join(R, 'full'), exist_ok=True)
parts = []
for i, nm in enumerate(['Main', 'PC2', 'PC3']):
    s = conv(nm)
    io.open(os.path.join(R, 'comps', 'pc-%d.html' % (i + 1)), 'w', encoding='utf-8', newline='\n').write(s)
    a = s.index('<div class="pg"'); a2 = s.index('>', a) + 1; b = s.rindex('</div>')
    parts.append((s[:a2], s[a2:b], s[b:]))
head = re.sub(r'<title>.*?</title>', '<title>PC版（1440px）｜セラミック治療ページ デザインカンプ</title>', parts[0][0], flags=re.S)
io.open(os.path.join(R, 'full', 'pc.html'), 'w', encoding='utf-8', newline='\n').write(head + ''.join(p[1] for p in parts) + parts[0][2])
used = set(names.values())
for f in os.listdir(os.path.join(R, 'img')):
    if f not in used: os.remove(os.path.join(R, 'img', f))
print(len(used), 'images')
