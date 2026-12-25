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
TITLE = '三宮のセラミック治療｜審美歯科なら神戸三宮アステオ歯科'
head = re.sub(r'<title>.*?</title>', '<title>%s</title>' % TITLE, parts[0][0], flags=re.S)
full = head + ''.join(p[1] for p in parts) + parts[0][2]

# ---- タブレット版（768px）・SP版（390px）：PC版の内容に、端末ごとのレイアウト指定を重ねて作る ----
BURGER = '<button type="button" aria-label="メニューを開く" style="width: 48px; height: 48px; border: 0; background: #071b3a; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 6px; cursor: pointer"><span style="display: block; width: 22px; height: 2px; background: #ffffff"></span><span style="display: block; width: 22px; height: 2px; background: #ffffff"></span><span style="display: block; width: 22px; height: 2px; background: #ffffff"></span></button>'
LOGO = '<a href="#top" style="display: flex; align-items: center; min-height: 48px"><img src="../img/%s" alt="神戸三宮アステオ歯科" style="height: 34px; width: auto; display: block"></a>'
HDR = {
 'tablet': '<header style="display: flex; align-items: center; justify-content: space-between; gap: 8px; height: 72px; padding: 0 16px 0 32px; background: #ffffff; border-bottom: 1px solid #e1e8f2; position: sticky; top: 0; z-index: 10">' + LOGO + '<div style="display: flex; align-items: center; gap: 8px"><a href="tel:0783324182" style="display: flex; align-items: center; min-height: 48px; padding: 4px 16px; background: #071b3a; color: #ffffff; text-decoration: none"><span class="gr" style="font-size: 20px; letter-spacing: .04em">078-332-4182</span></a><a href="#" style="display: flex; align-items: center; min-height: 48px; padding: 4px 18px; background: #8f6c1e; color: #ffffff; text-decoration: none; font-weight: 700; font-size: 15px">WEB予約</a>' + BURGER + '</div></header>',
 'sp': '<header style="display: flex; align-items: center; justify-content: space-between; gap: 8px; height: 64px; padding: 0 8px 0 16px; background: #ffffff; border-bottom: 1px solid #e1e8f2; position: sticky; top: 0; z-index: 10">' + LOGO + '<div style="display: flex; align-items: center; gap: 8px">' + BURGER + '</div></header>',
}
COMMON = """
.pg .in>img[style*="right: -116px"]{position:static!important;display:block;width:100%!important;object-fit:cover;-webkit-mask-image:none!important;mask-image:none!important;margin-top:24px}
#worry .in{display:flex;flex-direction:column}
#worry .in>*{order:2}#worry .in>div:first-of-type{order:0}#worry .in>img{order:1}
#compare .in>img{display:none!important}
#top{background:#ffffff!important;min-height:0!important;overflow:visible!important}
#top>img{position:absolute!important;top:0!important;left:0!important;width:100%!important;max-width:100%!important;object-fit:cover;-webkit-mask-image:none!important;mask-image:none!important}
#top>div:nth-of-type(1){width:auto!important;background:#ffffff!important;box-shadow:0 8px 24px rgba(7,27,58,.12)!important}
#top>div:nth-of-type(2){left:auto!important}
.pg [style*="max-width: 760px"]{grid-template-columns:minmax(0,1fr)!important;max-width:420px!important}
#scase [style*="grid-template-columns: 440px"]{grid-template-columns:minmax(0,1fr)!important;gap:20px!important}
#price .in>div[style*="gap: 40px"]{grid-template-columns:minmax(0,1fr)!important}
#price .in>ul{grid-template-columns:minmax(0,1fr)!important}
#risk .in>div[style*="grid-template-columns"]{grid-template-columns:minmax(0,1fr)!important;gap:24px!important}
#reserve [style*="grid-template-columns: 380px"]{grid-template-columns:minmax(0,1fr)!important}
.pg section[style*="background: #071b3a"]>.in{grid-template-columns:minmax(0,1fr)!important;gap:28px!important}
.pg section[style*="background: #071b3a"]>.in>div:last-child{border-left:0!important;padding-left:0!important;border-top:1px solid rgba(255,255,255,.3);padding-top:24px}
.pg footer .in{justify-content:center!important}
"""
CSS = {
 'tablet': COMMON + """
.pg{width:768px!important}
.pg .in{max-width:768px!important;padding:0 32px!important}
.pg section[style*="padding: 88px 0"]{padding:72px 0!important}
#reserve{padding:72px 0 0!important}
.pg h2{font-size:30px!important;letter-spacing:.08em!important}
.pg p[style*="font-size: 24px"]{font-size:22px!important}
#top{background:#dfe7f1!important;overflow:hidden!important;padding:20px 0!important}
#top>img{top:-10px!important;left:316px!important;width:560px!important;max-width:none!important;height:auto!important;-webkit-mask-image:linear-gradient(90deg,transparent,#000 13%)!important;mask-image:linear-gradient(90deg,transparent,#000 13%)!important}
#top>div:nth-of-type(1){zoom:.78;width:410px!important;margin:0 0 0 28px!important;padding:16px 20px 18px!important;gap:8px!important;background:rgba(255,255,255,.94)!important}
#top>div:nth-of-type(1)>img{height:32px!important}
#top h1{padding:7px 14px!important}
#top>div:nth-of-type(1)>p[style*="text-align: left"]{font-size:15px!important;line-height:1.7!important}
#top>div:nth-of-type(1)>div{gap:6px!important}
#top>div:nth-of-type(1)>div>a{min-height:52px!important;padding:6px 16px!important}
#top>div:nth-of-type(1) a span.gr{font-size:26px!important}
#top>div:nth-of-type(2){top:12px!important;right:116px}
#top>div:nth-of-type(2)>div{justify-content:flex-start!important;gap:8px!important}
#top>p{right:12px!important;bottom:12px!important;font-size:12px!important;padding:6px 8px!important}
#top .vt{font-size:19px!important;padding:10px 13px!important}
#top .vt[style*="margin-top: 40px"]{margin-top:8px!important}
#top+div{padding:12px 16px!important}
#top+div li{gap:6px!important;padding:4px 4px!important}
#top+div li>span.mc{font-size:15px!important}
#top+div svg{width:34px;height:34px}
#worry .in>img{height:260px!important;object-position:50% 30%!important}
#worry ul{gap:20px!important;padding:28px 24px!important;margin-top:36px!important}
#worry ul>li{width:calc((100% - 40px) / 3)!important}
#worry li svg{width:116px;height:116px}
#feature ol>li{width:calc((100% - 28px) / 2)!important}
#type .tb th[scope="col"]{font-size:15px!important;letter-spacing:0!important;padding:10px 4px!important}
#type .tb td{padding:12px 10px!important}
#type .in>ul{grid-template-columns:minmax(0,1fr)!important;gap:20px!important}
#type dl{grid-template-columns:220px minmax(0,1fr)!important}
#flow ol{grid-template-columns:repeat(2,minmax(0,1fr))!important;gap:24px!important}
#other ul{gap:16px!important}
#other li>div{padding:14px 14px 20px!important}
#other li h3{font-size:17px!important;letter-spacing:0!important}
#reserve>div:first-child>div:first-child{padding:0 28px 20px 32px!important}
#reserve>div:first-child>div:last-child>div:last-child{padding:40px 32px!important}
#reserve li.mc{font-size:16px!important}
.pg img[style*="height: 300px"]{height:220px!important}
""",
 'sp': COMMON + """
.pg{width:390px!important}
.pg .in{max-width:390px!important;padding:0 20px!important}
.pg section[style*="padding: 88px 0"]{padding:56px 0!important}
#reserve{padding:56px 0 0!important}
.pg h2{font-size:25px!important;letter-spacing:.06em!important;line-height:1.55!important}
.pg p[style*="font-size: 24px"]{font-size:19px!important;letter-spacing:.04em!important}
.pg h3[style*="font-size: 26px"]{font-size:21px!important}
.pg h3[style*="font-size: 21px"]{font-size:19px!important}
.pg :is(p,dd,dt,td,li,dl,div)[style*="font-size: 15px"]{font-size:16px!important}
.pg [style*="margin-top: 56px"]{margin-top:40px!important}
#top{padding:422px 0 32px!important}
#top>img{top:-28px!important;height:470px!important;object-position:20% 20%}
#top>div:nth-of-type(1){margin:0 16px!important;padding:24px 20px!important;gap:16px!important}
#top>div:nth-of-type(2){top:22px!important;right:12px}
#top>div:nth-of-type(2)>div{gap:6px!important;justify-content:flex-start!important}
#top>p{right:auto!important;left:54px!important;bottom:auto!important;top:338px!important;font-size:13px!important;padding:8px 10px!important}
#top .vt{font-size:22px!important;padding:10px 15px!important}
#top .vt[style*="margin-top: 40px"]{margin-top:24px!important}
#top+div{padding:8px 12px!important}
#top+div ul{grid-template-columns:repeat(2,minmax(0,1fr))!important}
#top+div li{gap:6px!important;padding:8px 4px!important}
#top+div li:nth-child(3){border-left:0!important}
#top+div li:nth-child(n+3){border-top:1px solid #c9dbef}
#top+div li>span.mc{font-size:15px!important;white-space:nowrap}
#top+div svg{width:34px;height:34px}
#top h1 span{font-size:22px!important}
#top a span.gr{font-size:26px!important}
#worry .in>img{height:200px!important;object-position:50% 30%!important}
#worry ul{gap:12px!important;padding:20px 12px!important;margin-top:28px!important}
#worry ul>li{width:calc((100% - 12px) / 2)!important;padding:14px 10px 16px!important}
#worry li svg{width:96px;height:96px}
#worry li h3{font-size:16px!important}
.pg div[style*="border-top: 3px solid #1f63b3"]{padding:28px 16px 32px!important}
.pg a span.gr[style*="font-size: 30px"]{font-size:26px!important}
#feature ol{gap:60px!important;margin-top:68px!important}
#feature ol>li{width:100%!important;padding:52px 12px 14px!important}
#feature li h3{min-height:0!important}
#scase ol>li{padding:20px 14px!important}
#scase dl{grid-template-columns:minmax(0,1fr)!important}
#scase figure img{height:140px!important}
.pg div[style*="margin-right: -6px"]{margin-right:-20px!important;overflow-x:auto}
#type .tb{min-width:600px}
#compare .tb{min-width:660px}
#type div[style*="margin-right: -6px"]::before,#compare div[style*="margin-right: -6px"]::before{content:"← 表は横にスクロールできます →";display:block;position:sticky;left:0;font-size:13px;color:#55637a;padding-bottom:6px}
#price .tb th,#price .tb td{padding:12px 6px!important}
#price .tb th[scope="row"]{font-size:14px!important}
#price .tb th[scope="col"]{font-size:15px!important;letter-spacing:0!important}
#price .tb span.mc{font-size:17px!important}
#feature img[alt^="保証期間"]{height:auto!important}
#type .in>ul{grid-template-columns:minmax(0,1fr)!important;gap:20px!important}
#type .in>ul>li>div{flex-direction:column;padding:16px 16px 20px!important;gap:14px!important}
#type .in>ul>li>div>img{width:100%!important;height:190px!important;object-fit:contain!important;background:#ffffff}
#type .in>ul>li>div>div{width:100%}
#type .in>div[style*="box-shadow"]{padding:20px 16px 22px!important}
#type dl{grid-template-columns:minmax(0,1fr)!important}
#warranty ul{grid-template-columns:minmax(0,1fr)!important;gap:12px!important}
#warranty>div:last-child{flex-direction:column;align-items:flex-start!important;gap:6px!important;padding:16px!important}
#flow ol{grid-template-columns:minmax(0,1fr)!important;gap:24px!important}
#risk .in>div>div>div{padding:18px 16px 0!important}
#faq summary{padding:14px 14px!important}
#faq summary h3{font-size:17px!important}
#faq details>div{padding:0 16px 18px!important}
#other ul{grid-template-columns:minmax(0,1fr)!important;gap:24px!important}
.pg section[style*="background: #071b3a"] p.mc[style*="font-size: 22px"]{font-size:20px!important;letter-spacing:.04em!important}
#reserve>div:first-child{flex-direction:column}
#reserve>div:first-child>div:first-child{padding:0 20px 24px!important}
#reserve h2{writing-mode:horizontal-tb!important;white-space:normal!important;text-align:center}
#reserve>div:first-child>div:last-child>img{width:100%!important;opacity:.3!important;-webkit-mask-image:none!important;mask-image:none!important}
#reserve>div:first-child>div:last-child>div:last-child{padding:36px 20px!important}
#reserve>div:last-child{padding:40px 0 48px!important}
#reserve .in>ul{grid-template-columns:minmax(0,1fr)!important;gap:12px!important}
#reserve li.mc{font-size:17px!important;flex-direction:row!important;gap:14px!important;text-align:left!important;justify-content:flex-start!important;padding:14px 18px!important}
#reserve .in>div[style*="380px"]{padding:20px 16px!important}
#reserve .in>div[style*="380px"] ul{grid-template-columns:minmax(0,1fr)!important}
.pg div[style*="padding: 32px 0"]>.in{grid-template-columns:minmax(0,1fr)!important}
.pg img[style*="height: 300px"]{height:220px!important}
""",
}
W = {'tablet': 768, 'sp': 390}; NM = {'tablet': 'タブレット版（768px）', 'sp': 'SP版（390px）'}
logo = name([k for k, v in B.items() if v == 'logo'][0])
for dev in ('tablet', 'sp'):
    t = full.replace('content="width=1440"', 'content="width=%d"' % W[dev], 1)
    t = re.sub(r'<header .*?</header>', lambda m: HDR[dev] % logo, t, count=1, flags=re.S)
    t = t.replace('</style>', CSS[dev] + '</style>', 1)
    io.open(os.path.join(R, 'full', dev + '.html'), 'w', encoding='utf-8', newline='\n').write(t)
io.open(os.path.join(R, 'full', 'pc.html'), 'w', encoding='utf-8', newline='\n').write(full)
used = set(names.values())
for f in os.listdir(os.path.join(R, 'img')):
    if f not in used: os.remove(os.path.join(R, 'img', f))
print(len(used), 'images')
