# -*- coding: utf-8 -*-
import os, json, re, sys
OUT = sys.argv[1]
B = {
 's3':'d813941c182d6a1c5ed5326f36edaecf', 's4':'60fae1114dc96cf1be388dc0667448d8', 's6':'ecc2990826e8ac886b87748c4f0856dd', 'olam':'7488d52593470a03c5c9cb22a62f7d5d', 'odir':'2458e6aa3e7aebd9f98f8dc416b21024', 'owhi':'f6092ee89abe5ea44445b17c99cbec0a', 'ncta':'f544b263814c4b7a39b460b094ecf926',
 'logo':'90bb8ab3c05008909cf72fabe1c7894e','fv':'d921412996b80cc2a9e497acb1e0f1af','tooth3d':'4f0f149060b3f663e28aea4fbba3e33b',
 'counsel':'f95359123284329da6c9c89316fce4c3','shield02':'7db2c1f93a70f580bfa3d2efe239bc8c','shield03':'0a313c17873ae4bbef852ab209437f74',
 'flow01':'c04e3475af1c16fabf9448929f837fe0','flow02':'828e2e50c015613751cfb43253528e74','flow06':'77d02964c1e7749557c852412c825eb8',
 'xb':'8cad12e08568bbc523f9466541b4fbf3','xa':'bee906e184fba7c348a10c99e07a8264','faqicon':'415282da8bbe9a04836ddf06741282a2',
 'doc':'56e598d85ba1ba3ab1a9c043f6209201','flowicon':'2e2ca30999849ef0c36a84af85a1d362','toothicon':'0d1c872fcf2adaf91c3609f178c11733',
 'p4':'ee571f7e7bdd34fce99369c226022c4b','p5':'7c5421e2d0419d3f1f914b107544ab2d','p6':'9487c9cbcb0cfc30e8c349e031274ba5','p7':'d31cff3e207a80bb74eda6c03503f4b5',
 'train':'38de2b74e4298ffaffb1466118f4aa54','talk':'7f8221ae9f319130c9852d806d60855d','ctooth':'4d81dd7847d73101c02b75ca9f125bf2',
 'cal':'972de13ba9b3aa8b44d123d6a5f09095','tel':'b01cf3d04f770acae0de8d0a3ff5ed45','map':'1f12335816d4ce94087c705ec22d0f2b',
 'room':'1dd2a14dea09b562b01b9e8981336587','worrybg':'afdbc3e2be92ae21c6e7d09980fa8427','cmpbg':'7b281cfd86e84bf0abf5b4a32131286b',
 'm1':'002dcfa88b315e8ec863a695f516c38a','m2':'24fb59c52960cfd8a0ad24067958edf7','m3':'7e005b908cefdb1fb4f46c953fc3c2ad','m4':'fb88c81fc29e252af81f847af52ad188',
 'f3':'75b78fd943d70f96e693300b2ed07143','f5':'7acebbba667bce2f35835f1b5b5bc454','p5pc':'3b0d43eb32b0fb802b1b0c0a5e723530','v1':'67aac6e153a0c418ab5d5a4cadb26987','v2':'1c4dc4f3f6ddaa5e5d2de784ecf88d0f',
 'v3':'085c540dd9d733c36df6088e2b7b1af8','v4':'7cfe4b4de6f42cb96f256f510f97f414','ex1':'55f55f569d198aa792df629c2c54bdba',
 'ex1a':'277fdf615d6632e10e81807fa10ae967','ex3b':'054baab34f25e7f172c0666720eab3dc','ex3':'cd95f7ffe65428bc941361d10426b3a1',
}
def img(k): return '/_blob/' + B[k]

HEAD = '''<!doctype html>
<html lang="ja">
<head>
<meta charset="utf-8">
<title>%s</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=EB+Garamond:ital,wght@0,400;0,500;1,400;1,500&amp;family=Noto+Serif+JP:wght@400;500;600;700&amp;family=Noto+Sans+JP:wght@400;500;700&amp;display=swap">
<style>
body{margin:0}
a{color:#1f63b3}a:hover{color:#071b3a}
.pg *{box-sizing:border-box}
.pg p,.pg h1,.pg h2,.pg h3,.pg h4,.pg ul,.pg ol,.pg dl,.pg dd,.pg figure{margin:0;padding:0}
.pg ul,.pg ol{list-style:none}
.pg :is(p,li,dd,dt,h1,h2,h3,a,figcaption,summary,td,th){text-wrap:pretty;word-break:auto-phrase}
.pg .in{max-width:1208px;margin:0 auto;padding:0 24px;position:relative}
.mc{font-family:"Noto Serif JP",serif}
.gr{font-family:"EB Garamond",serif}
.vt{writing-mode:vertical-rl}
.hex{clip-path:polygon(50%% 0,100%% 25%%,100%% 75%%,50%% 100%%,0 75%%,0 25%%)}
.pg details>summary{list-style:none;cursor:pointer}
.pg details>summary::-webkit-details-marker{display:none}
.tb{width:100%%;border-collapse:separate;border-spacing:0;overflow:clip}
</style>
</helmet>
<div class="pg" style="width: 1440px; max-width: 100%%; margin: 0 auto; font-family: 'Noto Sans JP', 'Hiragino Kaku Gothic ProN', Meiryo, sans-serif; color: #1b2a3d; font-size: 16px; line-height: 1.9; background: #ffffff; position: relative; overflow: clip">
'''
FOOT = '''</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{"$preview":{"width":1440,"height":%d}}'>
class Component extends DCLogic {
renderVals() {
return {};
}
}
</script>
</body>
</html>
'''
BL = 'color: #1f63b3'
def h2(t, lead='', icon=None):
    s = ''
    if icon: s += '<img src="%s" alt="" style="display: block; width: 64px; height: 64px; object-fit: contain; margin: 0 auto 10px">' % img(icon)
    s += '<h2 class="mc" style="text-align: center; font-size: 34px; font-weight: 500; letter-spacing: .1em; line-height: 1.6; color: #071b3a">%s</h2><span aria-hidden="true" style="display: block; width: 56px; height: 2px; background: #b08d4a; margin: 18px auto 0"></span>\n' % t
    if lead: s += '<p style="text-align: center; color: #55637a; margin-top: 18px; font-size: 16px">%s</p>\n' % lead
    return s
def concl(t, sub='', link=''):
    s = '<div style="margin-top: 48px; text-align: center"><span aria-hidden="true" style="display: block; width: 0; height: 0; margin: 0 auto 16px; border-left: 14px solid transparent; border-right: 14px solid transparent; border-top: 12px solid #1f63b3"></span><p class="mc" style="font-size: 24px; font-weight: 600; line-height: 1.7; color: #071b3a">%s</p>' % t
    if sub: s += '<p style="margin-top: 10px; font-size: 16px; color: #2c3e57">%s</p>' % sub
    if link: s += '<p style="margin-top: 10px; font-size: 16px; line-height: 1.6"><a href="#" style="color: #1f63b3">%s →</a></p>' % link
    return s + '</div>\n'
def btn(t):
    return '<p style="text-align: center; margin-top: 28px"><a href="#" style="display: inline-flex; align-items: center; min-height: 52px; padding: 10px 32px; border: 1px solid #071b3a; color: #071b3a; text-decoration: none; font-size: 15px; letter-spacing: .04em; line-height: 1.6">%s</a></p>\n' % t
def tlink(t):
    return '<p style="margin-top: 10px; font-size: 15px; line-height: 1.6"><a href="#" style="color: #1f63b3">%s →</a></p>' % t
TBD = '<span style="display: inline-block; background: #fbf3dc; color: #7a5a12; font-size: 13px; font-weight: 700; padding: 1px 8px; line-height: 1.7; white-space: nowrap">医院確認項目</span>'
WEB = '<a href="#" style="display: flex; align-items: center; justify-content: center; gap: 12px; min-height: 64px; padding: 10px 16px; background: #8f6c1e; color: #ffffff; text-decoration: none; font-weight: 700; font-size: 17px; letter-spacing: .06em; line-height: 1.5; text-align: center"><span style="flex: none; width: 48px; height: 48px; display: flex; align-items: center; justify-content: center"><img src="%s" alt="カレンダーのアイコン" style="width: 36px; height: 36px; object-fit: contain; display: block"></span><span style="white-space: nowrap">24時間WEB予約はこちら<span aria-hidden="true" style="margin-left: 8px">〉</span></span></a>' % img('cal')
def telb(bg='#071b3a', fg='#ffffff'):
    return '<a href="tel:0783324182" style="display: flex; align-items: center; justify-content: center; gap: 12px; min-height: 64px; padding: 10px 16px; background: %s; color: %s; text-decoration: none; line-height: 1.35; text-align: center"><span style="flex: none; width: 48px; height: 48px; display: flex; align-items: center; justify-content: center"><img src="%s" alt="電話のアイコン" style="width: 36px; height: 36px; object-fit: contain; display: block"></span><span style="display: flex; flex-direction: column; align-items: center"><span style="font-size: 13px">お電話でのご予約・ご相談</span><span class="gr" style="font-size: 30px; letter-spacing: .06em">078-332-4182</span></span></a>' % (bg, fg, img('tel'))
def cta(title, sub):
    return ('<div style="margin-top: 56px; background: #f4f6f9; border-top: 3px solid #1f63b3; padding: 36px 32px 40px; text-align: center"><h3 class="mc" style="font-size: 26px; font-weight: 500; letter-spacing: .08em; color: #071b3a; line-height: 1.5">%s</h3><p style="margin-top: 8px; font-size: 16px; color: #2c3e57">%s</p>'
            '<div style="display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 12px; max-width: 760px; margin: 20px auto 0">%s%s</div></div>\n') % (title, sub, WEB, telb())
CHECK = '<svg aria-hidden="true" width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="#1f63b3" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" style="flex: none"><path d="M4 12.5l5 5L20 6.5"></path></svg>'
TOOTH = 'M7.2 3.2c-2.1 0-3.7 1.7-3.7 4.1 0 2 .6 3.4 1 5.4.4 2.1.6 7.9 2 7.9s1.4-5 3.5-5 2.1 5 3.5 5 1.6-5.8 2-7.9c.4-2 1-3.4 1-5.4 0-2.4-1.6-4.1-3.7-4.1-1.5 0-2 .8-2.8.8s-1.3-.8-2.8-.8z'
def ticon(extra, size=64, col='#1f4e8c'):
    return '<svg aria-hidden="true" width="%d" height="%d" viewBox="0 0 28 26" fill="none" stroke="%s" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round" style="display: block"><path d="%s"></path>%s</svg>' % (size, size, col, TOOTH, extra)
G = 'stroke="#b08d4a"'
def wicon(extra, uid, size=120, vb='-5 -6 38 38', sw='.7'):
    g = 'wg%s' % uid
    e = extra.replace(G, '').replace('stroke-width="2"', 'stroke-width="1.15"').replace('stroke-width="1.8"', 'stroke-width="1.3"')
    return ('<svg aria-hidden="true" width="%d" height="%d" viewBox="%s" fill="none" stroke="url(#%s)" stroke-width="%s" stroke-linecap="round" stroke-linejoin="round" style="display: block; margin: 0 auto"><defs><linearGradient id="%s" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="28" y2="26"><stop offset="0" stop-color="#a47a26"></stop><stop offset=".5" stop-color="#d6b25c"></stop><stop offset="1" stop-color="#a47a26"></stop></linearGradient></defs><path d="%s"></path>%s</svg>') % (size, size, vb, g, sw, g, TOOTH, e)
ICONS = [
 '<path %s d="M22 2.5v4M20 4.5h4M24.5 9v2.4M23.3 10.2h2.4"></path>' % G,
 '<circle %s cx="22.5" cy="18.5" r="4.2"></circle><path %s d="M22.5 16.3v2.4l1.6 1"></path>' % (G, G),
 '<path %s stroke-width="2" d="M1.5 12.6c3 1.6 5 1.6 8.3 0s5.3-1.6 8.3 0"></path>' % G,
 '<circle %s cx="22.5" cy="6.5" r="4.2"></circle><path %s d="M19.6 9.4l5.8-5.8"></path>' % (G, G),
 '<path %s d="M20.6 5.2c0-1.4 1-2.4 2.3-2.4s2.3 1 2.3 2.2c0 1.8-2.3 1.9-2.3 3.8"></path><path %s stroke-width="1.8" d="M22.9 11.6v.1"></path>' % (G, G),
]

# ---------------- Board A ----------------
nav = ''.join('<li style="border-left: 1px solid #c3ccd8%s"><a href="#" style="display: block; padding: 4px 18px; text-decoration: none; color: #1b2a3d; font-size: 14px; line-height: 1.6">%s</a></li>' % ('; border-right: 1px solid #c3ccd8' if i == 5 else '', t) for i, t in enumerate(['当院の特徴', '症例', '種類と選び方', '料金と保証', '治療の流れ', 'アクセス']))
A = '<header style="background: #ffffff; border-bottom: 1px solid #e1e8f2; position: sticky; top: 0; z-index: 10"><div class="in" style="display: flex; align-items: center; gap: 24px; height: 84px; max-width: 1392px"><a href="#top" style="display: flex; align-items: center"><img src="%s" alt="神戸三宮アステオ歯科" style="height: 40px; width: auto; display: block"></a><nav aria-label="グローバルナビゲーション" style="margin-left: auto"><ul style="display: flex">%s</ul></nav><a href="#" style="display: flex; align-items: center; min-height: 52px; padding: 6px 18px; background: #8f6c1e; color: #ffffff; text-decoration: none; font-weight: 700; font-size: 14px; line-height: 1.4">WEB予約</a><a href="tel:0783324182" style="display: flex; flex-direction: column; text-decoration: none; color: #071b3a; line-height: 1.3"><span style="font-size: 12px; color: #55637a">ご予約・ご相談</span><span class="gr" style="font-size: 24px; letter-spacing: .04em">078-332-4182</span></a></div></header>\n' % (img('logo'), nav)
tiles = ''
for t, ic in [('金属を使わない', ICONS[3]), ('素材ごとに保証', '<path %s d="M22.5 2.6l3.4 1.3v2.9c0 2.2-1.4 3.8-3.4 4.6-2-.8-3.4-2.4-3.4-4.6V3.9z"></path>' % G), ('料金を掲載', '<circle %s cx="22.5" cy="6.6" r="4.3"></circle><path %s d="M20.9 4.6l1.6 2.2 1.6-2.2M22.5 6.8v2.4M21 7.4h3"></path>' % (G, G)), ('症例を掲載', ICONS[0])]:
    tiles += '<li style="background: #ffffff; border: 1px solid #c9dbef; padding: 8px 6px 6px; text-align: center; display: flex; flex-direction: column; align-items: center; justify-content: flex-start"><span class="mc" style="font-size: 15px; font-weight: 600; color: #1f4e8c; line-height: 1.4">%s</span><span style="display: block; margin-top: 2px">%s</span></li>' % (t, wicon(ic, 'f%d' % len(tiles), 48, '-1 -2 30 30', '1'))
A += '''<section id="top" style="position: relative; min-height: 660px; background: #dfe7f1; overflow: hidden; padding: 36px 0 40px">
<img src="%s" alt="診療中の院長" style="position: absolute; top: -22px; left: max(690px, calc(100%% - 725px)); width: 1120px; max-width: none; height: auto; -webkit-mask-image: linear-gradient(90deg, transparent, #000 13%%); mask-image: linear-gradient(90deg, transparent, #000 13%%)">
<div style="position: relative; z-index: 1; margin-left: max(24px, calc((100%% - 1160px) / 2)); width: 460px; background: rgba(255,255,255,.94); padding: 26px 30px 28px; display: flex; flex-direction: column; align-items: center; gap: 12px; text-align: center; box-shadow: 0 10px 30px rgba(7,27,58,.12)">
<img src="%s" alt="神戸三宮アステオ歯科" style="height: 40px; width: auto; display: block">
<p class="mc" style="font-size: 14px; color: #55637a; letter-spacing: .04em">JR三ノ宮駅西口すぐ「神戸三宮アステオ歯科」</p>
<h1 class="mc" style="width: 100%%; background: #071b3a; color: #ffffff; font-size: 17px; font-weight: 500; letter-spacing: .08em; padding: 10px 14px; line-height: 1.5">三宮の <span style="color: #e3c98a; font-size: 24px; font-weight: 700">セラミック治療</span></h1>
<p class="mc" style="font-size: 17px; font-weight: 700; color: #071b3a; line-height: 1.7">前歯の差し歯も、奥歯の銀歯も。<br>周りの歯に合わせた、<span style="display: inline-block"><span style="color: #1f63b3">自然な白さのセラミック</span>に。</span></p>
<p style="font-size: 16px; color: #2c3e57; line-height: 1.85; text-align: left">神戸・三宮の審美歯科として、1本からセラミック治療を行っています。素材ごとの料金・保証期間と、費用つきの症例を掲載しています。</p>
<ul style="display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 8px; width: 100%%">%s</ul>
<div style="display: grid; grid-template-columns: repeat(1, minmax(0, 1fr)); gap: 8px; width: 100%%"><a href="tel:0783324182" style="display: flex; align-items: center; justify-content: center; gap: 12px; min-height: 64px; padding: 10px 16px; background: #071b3a; color: #ffffff; text-decoration: none; line-height: 1.35; text-align: center"><span style="display: flex; flex-direction: column; align-items: center"><span style="font-size: 13px">お電話でのご予約・ご相談</span><span class="gr" style="font-size: 30px; letter-spacing: .06em">078-332-4182</span></span></a><a href="#" style="display: flex; align-items: center; justify-content: center; gap: 12px; min-height: 64px; padding: 10px 16px; background: #8f6c1e; color: #ffffff; text-decoration: none; font-weight: 700; font-size: 17px; letter-spacing: .06em; line-height: 1.5; text-align: center"><span style="white-space: nowrap">24時間WEB予約はこちら<span aria-hidden="true" style="margin-left: 8px">〉</span></span></a></div>
</div>
<div style="position: absolute; top: 48px; left: max(600px, calc((100%% - 1160px) / 2 + 500px))"><div style="display: flex; flex-direction: row-reverse; justify-content: flex-end; align-items: flex-start; gap: 14px"><p class="vt mc" style="background: #ffffff; font-size: 34px; font-weight: 600; letter-spacing: .06em; padding: 18px 10px; line-height: 1.2; color: #071b3a; white-space: nowrap">素材ごとに保証 <span style="text-combine-upright: all">1</span>〜<span style="text-combine-upright: all">3</span>年</p><p class="vt mc" style="background: #ffffff; font-size: 34px; font-weight: 700; letter-spacing: .06em; padding: 18px 10px; line-height: 1.2; color: #1f63b3; white-space: nowrap; margin-top: 56px">費用つきの症例を掲載</p></div><p class="mc" style="margin-top: 14px; background: #1f4e8c; color: #ffffff; font-size: 18px; letter-spacing: .06em; padding: 10px 16px; line-height: 1.5; white-space: nowrap; text-align: center">詰め物 66,000円〜・被せ物 99,000円〜<br>（税込・1本）</p></div>
</section>
''' % (img('fv'), img('logo'), tiles)
# worry
wc = ''
for t, ic in zip(['昔入れた前歯の差し歯だけ、色が違う', '被せ物と歯ぐきの境目が黒くなってきた', '笑うと<br>奥の銀歯が見える', '金属アレルギーが心配で、銀歯を外したい', 'セラミックにしたいが、どの素材がよいか分からない'], [ICONS[1], ICONS[2], ICONS[0], ICONS[3], ICONS[4]]):
    wc += '<li style="width: calc((100%% - 96px) / 5); background: #ffffff; padding: 20px 14px 22px; text-align: center; box-shadow: 0 6px 18px rgba(7,27,58,.06)">%s<h3 class="mc" style="margin-top: 12px; font-size: 17px; font-weight: 600; color: #071b3a; line-height: 1.55">%s</h3></li>' % (wicon(ic, len(wc)), t)
A += '<section id="worry" style="padding: 88px 0; background: #ffffff"><div class="in"><img src="%s" alt="" style="position: absolute; right: -116px; top: -88px; width: 330px; height: 412px; object-fit: cover; object-position: 50%% 30%%; -webkit-mask-image: linear-gradient(90deg, transparent, #000 45%%); mask-image: linear-gradient(90deg, transparent, #000 45%%)"><div style="position: relative">' % img('worrybg')
A += h2('差し歯や銀歯の色が、<span style="display: inline-block; %s">気になっていませんか</span>' % BL, '次のようなお悩みはありませんか。') + '</div>\n'
A += '<ul style="display: flex; flex-wrap: wrap; justify-content: center; gap: 24px; margin-top: 44px; background: #f4f6f9; padding: 36px 32px; position: relative">%s</ul>\n' % wc
A += concl('どれも、<span style="%s">セラミックの詰め物・被せ物</span>で改善を目指せます。' % BL, '詰め物・被せ物を白い素材に作り替える治療です。')
A += cta('セラミック治療のご相談・ご予約', '気になる歯が1本でもご相談いただけます。') + '</div></section>\n'
# features
def feat(n, col, title, body, media, tcol='#1f4e8c', extra=''):
    return ('<li style="position: relative; width: calc((100%% - 56px) / 3); background: #dfe7f1; padding: 56px 20px 22px; display: flex; flex-direction: column"><div class="hex" style="position: absolute; top: -40px; left: 50%%; transform: translateX(-50%%); width: 84px; height: 92px; background: %s; color: #ffffff; display: flex; align-items: center; justify-content: center; text-align: center"><span class="mc" style="font-size: 14px; font-weight: 600; line-height: 1.3; letter-spacing: .04em">特徴<br><span class="gr" style="font-size: 24px">%d</span></span></div>'
            '<h3 class="mc" style="background: %s; color: #ffffff; text-align: center; font-size: 18px; font-weight: 600; padding: 10px 12px; margin: 0 -8px; line-height: 1.5; min-height: 74px; display: flex; align-items: center; justify-content: center">%s</h3><div style="background: #ffffff; padding-bottom: 22px; flex: 1 1 auto">%s<p style="margin: 18px 20px 0; font-size: 15px; color: #2c3e57; line-height: 1.8">%s</p>%s</div></li>') % (col, n, col, title, media, body, extra)
def fimg(k, pos='50% 50%', fit='cover'): return '<img src="%s" alt="" style="width: 100%%; height: 190px; object-fit: %s; object-position: %s; display: block; background: #ffffff">' % (img(k), fit, pos)
def fcrop(k): return '<div style="height: 190px; overflow: hidden; position: relative; background: #ffffff"><img src="%s" alt="" style="position: absolute; top: 50%%; left: -161%%; width: 275%%; max-width: none; height: auto; transform: translateY(-50%%); display: block"></div>' % img(k)
wr = '<img src="%s" alt="保証期間：セレック1年、エンプレス2年、オールジルコニア3年" style="width: 100%%; height: 190px; object-fit: cover; object-position: 50%% 50%%; display: block; background: #f3f6fb">' % img('f5')
def fx(t): return '<div style="margin: 0 20px">%s</div>' % tlink(t)
fl = feat(1, '#1b2a3d', '1本だけの治療でも、<br>周りの歯の色に合わせて作ります', '気になる歯が1本でもご相談いただけます。セラミックは、周りの歯の色に合わせて作れます。エンプレスは歯科技工士が手作業で作るセラミックで、天然の歯の色や透明感を再現できます。', fimg('shield03'))
fl += feat(2, '#1f4e8c', '前歯も奥歯も、<br>金属を使わずに治せます', 'ノンメタル（メタルフリー）治療とは、金属を使わずに行う治療のことです。金属アレルギーや、ガルバニ電流（お口の中の金属の間に流れる弱い電流）が生じません。前歯だけでなく奥歯も治療でき、自然な咬み合わせになります。', fimg('f3'), extra=fx('アマルガム（古い金属の詰め物）の除去について'))
fl += feat(3, '#8f6c1e', 'セラミックにするときも、<br>削る量をできるだけ抑えます', '虫歯が深い歯でも、ドックスベストセメントやMTAセメントという薬剤を使って、神経を残せる場合があります。神経を残した歯には、歯の状態に合わせて詰め物・被せ物を入れます。神経を残せるかどうかは、検査のうえで判断します。', fimg('shield02', fit='contain'), extra=fx('神経を残す治療について'))
fl += feat(4, '#1b2a3d', '見積もりを見てから、<br>受けるかどうかを決められます', '初診ではレントゲン検査などを行い、カウンセリングと治療のご説明をします。カウンセリングルームまたは診療台の横で、大画面モニターやiPadを使い、歯の状態をお見せしながらご説明します。治療内容のお見積もりをお出しし、納得いただいてから治療を始めます。', fimg('counsel', '50% 20%'))
fl += feat(5, '#1f4e8c', '入れたあとも、素材ごとに<br>1〜3年の保証があります', 'セラミックの詰め物・被せ物には、素材ごとに保証期間を設けています。保証の条件は「保証期間と保証の条件」でご案内しています。', wr, extra=fx('保証期間と保証の条件を見る'))
A += '<section id="feature" style="padding: 88px 0; background: #eef1f5"><div class="in"><p class="mc" style="text-align: center; font-size: 24px; font-weight: 600; letter-spacing: .1em; color: #071b3a">1本から、削る量を抑えて。</p>\n<h2 class="mc" style="text-align: center; font-size: 34px; font-weight: 500; letter-spacing: .1em; line-height: 1.6; color: #071b3a; margin-top: 4px">神戸三宮アステオ歯科の<span style="%s">セラミック治療</span></h2><span aria-hidden="true" style="display: block; width: 56px; height: 2px; background: #b08d4a; margin: 18px auto 0"></span>\n<p style="text-align: center; color: #55637a; margin-top: 18px; font-size: 16px">当院は、歯をできるだけ削らない・抜かない方針で治療を行っています。<br>セラミック治療も、その続きとして行っています。</p>\n' % BL
A += '<ol style="display: flex; flex-wrap: wrap; justify-content: center; gap: 72px 28px; margin-top: 76px">%s</ol>\n' % fl
A += concl('根の治療が必要な歯も、<span style="display: inline-block"><span style="%s">当院で続けて治療</span>できます。</span>' % BL, link='根管治療について') + '</div></section>\n'
# cases
def case(n, title, b, a, rows, cap=''):
    dl = ''.join('<dt class="mc" style="padding: 10px 14px; background: #e6ebf2; font-weight: 600; color: #071b3a; border-bottom: 1px solid #ffffff">%s</dt><dd style="padding: 10px 16px; color: #2c3e57; border-bottom: 1px solid #f4f6f9">%s</dd>' % r for r in rows)
    capp = '<p style="grid-column: 1 / -1; font-size: 14px; line-height: 1.7; color: #55637a; text-align: left">%s</p>' % cap if cap else ''
    return ('<li style="background: #f4f6f9; padding: 28px 32px"><div style="display: flex; align-items: baseline; flex-wrap: wrap; gap: 4px 16px; padding-bottom: 12px; border-bottom: 1px solid #c3ccd8"><p class="gr" style="font-style: italic; font-size: 26px; color: #1f63b3; line-height: 1.2">CASE %d</p><h3 class="mc" style="font-size: 21px; font-weight: 600; color: #071b3a; line-height: 1.5">%s</h3></div>'
            '<div style="display: grid; grid-template-columns: 440px minmax(0, 1fr); gap: 32px; margin-top: 18px; align-items: start"><div style="display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 8px"><figure style="background: #ffffff"><p class="gr" style="background: #3d4b60; color: #ffffff; text-align: center; font-size: 15px; letter-spacing: .16em; padding: 3px 0; line-height: 1.5">BEFORE</p><img src="%s" alt="治療前" style="width: 100%%; height: 180px; object-fit: cover; display: block"></figure><figure style="background: #ffffff"><p class="gr" style="background: #1f63b3; color: #ffffff; text-align: center; font-size: 15px; letter-spacing: .16em; padding: 3px 0; line-height: 1.5">AFTER</p><img src="%s" alt="治療後" style="width: 100%%; height: 180px; object-fit: cover; display: block"></figure>%s</div>'
            '<dl style="display: grid; grid-template-columns: 140px minmax(0, 1fr); background: #ffffff; font-size: 15px; line-height: 1.75">%s</dl></div></li>') % (n, title, img(b), img(a), capp, dl)
RISK = '歯を削る必要があります。治療後に一時的にしみる場合や、強い力がかかると欠けたり割れたりする場合があります。'
cs = case(1, '前歯2本の虫歯とすき間を、セラミックで治した症例', 'ex1', 'ex1a', [
 ('主訴', '前歯2本の虫歯と、以前治療した部分が古くなったことで、見た目とすき間が気になる。'),
 ('治療内容', '前歯2本を治療し、すき間をなくしました。<br>素材：' + TBD),
 ('治療期間・回数', TBD), ('費用', TBD), ('リスク・副作用', RISK)])
cs += case(2, '前歯の被せ物を、セラミックでやり替えた症例', 'xb', 'xa', [
 ('主訴', '他院で「抜歯してインプラントかブリッジしかない」と言われ、当院を受診されました。来院時は被せ物が入っており、歯の根の先に大きく膿が溜まっていました。'),
 ('治療内容', '精密根管治療を行い、根の先の骨が治ったことを確認したうえで、セラミックの被せ物（クラウン）1本を入れました。<a href="#" style="color: #1f63b3">詳しい経過は根管治療症例一覧へ →</a>'),
 ('治療期間・回数', '約1年（根管充填後の経過観察を含む）'),
 ('費用', '1歯 258,500円（税込）<br>※内訳：根管治療 110,000円、ファイバーコア 22,000円、セラミッククラウン 126,500円'),
 ('リスク・副作用', '根管治療は、症例によっては治療を行っても100％完治するとは限りません。セラミックは、強い力がかかると欠けたり割れたりする場合があります。')],
 'BEFORE＝根管充填時のX線写真。根の先に黒い影が写っています。AFTER＝約1年後。黒い影がなくなり、骨の治癒が認められます。')
cs += case(3, '銀歯を白い詰め物・被せ物に替えた症例（奥歯）', 'ex3b', 'ex3', [
 ('主訴', '右の奥歯に金属の被せ物と小さな詰め物があり、見た目が気になる。'),
 ('治療内容', '金属の被せ物と詰め物を、白い素材に替えました。<br>素材・本数：' + TBD),
 ('治療期間・回数', TBD), ('費用', TBD), ('リスク・副作用', RISK)])
A += '<section id="scase" style="padding: 88px 0; background: #ffffff"><div class="in">' + h2('セラミック治療の症例<span style="display: inline-block; font-size: .7em">（費用・期間・リスクつき）</span>', '当院で行ったセラミック治療の一例を、費用とリスクとあわせてご紹介します。')
A += '<ol style="display: flex; flex-direction: column; gap: 28px; margin-top: 44px">%s</ol>\n' % cs
A += btn('審美歯科の症例をもっとみる →') + '<p style="margin-top: 16px; text-align: center; font-size: 14px; color: #55637a">症例は一例です。患者さまの状態に合わせて、治療方法をご提案いたします。</p>\n'
A += cta('ご自身の歯なら、どの素材でいくらになるか。<br>見積もりでお伝えします', 'お見積もりをご覧いただいてから、治療を受けるかどうかを決められます。') + '</div></section>\n'

# ---------------- Board B ----------------
TH = 'class="mc" scope="col" style="width: %s; background: %s; color: #ffffff; text-align: center; font-size: 17px; font-weight: 600; padding: 12px 8px; letter-spacing: .06em; line-height: 1.5; border-right: 6px solid %s; border-bottom: 6px solid %s"'
def table(cls, heads, rows, sec, hl=None, rowbg='#ffffff', aria=''):
    s = '<table class="tb" aria-label="%s"><thead><tr>' % aria
    for i, (t, w) in enumerate(heads):
        bg = '#1f63b3' if hl == i else ('#071b3a' if i == 0 else '#3d4b60')
        if t == '<br>': bg = sec
        s += '<th %s>%s</th>' % (TH % (w, bg, sec, sec), t)
    s += '</tr></thead><tbody>'
    for r in rows:
        s += '<tr>'
        for i, c in enumerate(r):
            if i == 0:
                s += '<th class="mc" scope="row" style="background: #e6ebf2; font-size: 16px; font-weight: 600; color: #071b3a; padding: 14px 12px; line-height: 1.5; text-align: center; border-right: 6px solid %s; border-bottom: 6px solid %s">%s</th>' % (sec, sec, c)
            else:
                bg, fg = ('#eef5fd', '#071b3a; font-weight: 500') if hl == i else (rowbg, '#2c3e57')
                s += '<td style="background: %s; padding: 14px 16px; font-size: 15px; color: %s; line-height: 1.7; border-right: 6px solid %s; border-bottom: 6px solid %s">%s</td>' % (bg, fg, sec, sec, c)
        s += '</tr>'
    return s + '</tbody></table>'
Bd = '<section id="type" style="padding: 88px 0; background: #eef1f5"><div class="in">' + h2('セラミックはどれを選べばいい？ <span style="display: inline-block">4つの素材の違い</span>', '当院で扱う4つの素材を、見た目・強さ・使える場所・料金・保証で比べました。', 'toothicon')
Bd += '<div style="margin-top: 40px; margin-right: -6px">' + table('t1', [('素材', '17%'), ('見た目', '20%'), ('強さ', '19%'), ('使える場所', '17%'), ('被せ物の料金（税込）', '17%'), ('保証', '10%')], [
 ['セレック', '歯に近い白さ', '奥歯のかむ力に対応', '奥歯のみ', '99,000円', '1年'],
 ['エンプレス', '透明感があり、周りの歯の色に合わせて作れる', '前歯・奥歯のどちらにも使える強さ', 'すべての歯', '115,500円<br><span style="font-size: 13px">前歯は126,500円</span>', '2年'],
 ['オールジルコニア', '白い。透明感は控えめ', '割れにくい', 'すべての歯<br><span style="font-size: 13px">強い力がかかる奥歯向き</span>', '137,500円<br><span style="font-size: 13px">前歯の加算なし</span>', '3年'],
 ['ジルコニア＋<br>セラミック', '透明感があり、自然な見た目', '内側のジルコニアで強さを確保', '前歯など、見た目を大事にしたい場所', '165,000円', TBD],
], '#eef1f5', aria='セラミックの素材の比較') + '</div>\n'
Bd += '<p style="margin-top: 10px; font-size: 13px; color: #55637a">※「見た目」「強さ」は素材の一般的な特徴です。料金は被せ物（クラウン）1本あたりの金額です。</p>\n'
def mat(title, sub, body, k, tags, link=''):
    media = '<img src="%s" alt="" style="width: 150px; height: 112px; object-fit: cover; display: block; flex: none; border: 1px solid #e6ebf2">' % img(k) if k else '<div data-picture-slot style="width: 150px; height: 112px; flex: none; background: #e6ebf2; color: #55637a; font-size: 13px; display: flex; align-items: center; justify-content: center">素材の写真</div>'
    tg = ''.join('<li style="border: 1px solid #1f63b3; color: #1f4e8c; font-size: 13px; font-weight: 700; padding: 1px 10px; line-height: 1.7; background: #ffffff">%s</li>' % t for t in tags)
    return ('<li style="background: #ffffff; box-shadow: 0 6px 18px rgba(7,27,58,.06)"><h3 class="mc" style="background: #1f63b3; color: #ffffff; text-align: center; font-size: 19px; font-weight: 600; padding: 12px 10px; letter-spacing: .04em; line-height: 1.5">%s<span style="font-size: 15px; font-weight: 500">%s</span></h3>'
            '<div style="padding: 20px 22px 24px; display: flex; gap: 20px; align-items: flex-start">%s<div style="flex: 1 1 0; min-width: 0"><ul style="display: flex; flex-wrap: wrap; gap: 6px">%s</ul><p style="margin-top: 10px; font-size: 15px; color: #2c3e57; line-height: 1.8">%s</p>%s</div></div></li>') % (title, sub, media, tg, body, link)
ms = mat('セレック', '（奥歯の詰め物・被せ物）', 'コンピューターで歯の形を計測し、機械でセラミックのブロックを削り出して作ります。当院では奥歯のみに対応しています。保険の白い被せ物（CAD/CAM冠）とは素材が異なります。', 'm1', ['奥歯のみ', '保証1年'], tlink('CAD/CAM冠との違いを見る'))
ms += mat('エンプレス', '（透明感のあるセラミック）', '歯科技工士が手作業で作るセラミックです。天然の歯の色や透明感を再現でき、すべての歯に使えます。周りの歯の色に合わせて作ります。', 'm2', ['すべての歯', '保証2年'])
ms += mat('オールジルコニア', '（強い力がかかる奥歯に）', 'ジルコニアはセラミックの一種で、割れにくい素材です。強い力がかかる奥歯に向いています。前歯に使う場合も、料金の加算はありません。', 'm3', ['前歯の加算なし', '保証3年'])
ms += mat('ジルコニア＋セラミック', '（強さと見た目の両方を求める方に）', '内側がジルコニア、外側がセラミックの2層でできた被せ物です。前歯など、見た目を大事にしたい場所に向いています。', 'm4', ['前歯向き', '保証：医院確認項目'])
Bd += '<ul style="display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 28px; margin-top: 48px">%s</ul>\n' % ms
sel = ''.join('<dt class="mc" style="padding: 14px 16px; background: #e6ebf2; font-weight: 600; color: #071b3a; border-bottom: 1px solid #ffffff; font-size: 16px; line-height: 1.6">%s</dt><dd style="padding: 14px 20px; color: #2c3e57; border-bottom: 1px solid #f4f6f9; font-size: 15px; line-height: 1.75">%s</dd>' % r for r in [
 ('前歯', '透明感を大事にする場合はエンプレス、強さも求める場合はジルコニア＋セラミック'),
 ('奥歯', 'セレック、またはオールジルコニア'),
 ('歯ぎしり・食いしばりのある方', '割れにくいオールジルコニア'),
 ('根の治療をした歯', '土台を立てたうえで、歯の場所に合わせて素材を選びます')])
Bd += '<div style="margin-top: 48px; background: #ffffff; box-shadow: 0 6px 18px rgba(7,27,58,.06); padding: 28px 32px 30px"><div style="display: flex; align-items: baseline; flex-wrap: wrap; gap: 4px 16px; padding-bottom: 12px; border-bottom: 1px solid #c3ccd8"><p class="gr" style="font-style: italic; font-size: 26px; color: #1f63b3; line-height: 1.2">How to choose</p><h3 class="mc" style="font-size: 21px; font-weight: 600; color: #071b3a; line-height: 1.5">前歯なら？ 奥歯なら？ 場所ごとの選び方</h3><span style="margin-left: auto">%s</span></div><dl style="display: grid; grid-template-columns: 280px minmax(0, 1fr); margin-top: 18px">%s</dl></div>\n' % (TBD, sel)
Bd += concl('実際には、歯の状態を拝見したうえで<span style="%s">素材をご提案</span>します。' % BL) + '</div></section>\n'
# price
def ptable(title, en, heads, rows, note, sub=''):
    if sub: return '<div><div style="display: flex; align-items: baseline; gap: 14px; padding-bottom: 10px"><p class="gr" style="font-style: italic; font-size: 26px; color: #1f63b3; line-height: 1.2">%s</p><h3 class="mc" style="font-size: 21px; font-weight: 600; color: #071b3a; line-height: 1.5">%s</h3></div><div style="margin-right: -6px">%s</div><h3 class="mc" style="margin-top: 18px; padding-left: 10px; border-left: 3px solid #1f63b3; font-size: 17px; font-weight: 600; color: #071b3a; line-height: 1.5">%s</h3><p style="margin-top: 8px; font-size: 14px; color: #55637a; line-height: 1.7">%s</p></div>' % (en, title, table('tp', heads, rows, '#ffffff', rowbg='#f4f6f9', aria=title), sub, note)
    return '<div><div style="display: flex; align-items: baseline; gap: 14px; padding-bottom: 10px"><p class="gr" style="font-style: italic; font-size: 26px; color: #1f63b3; line-height: 1.2">%s</p><h3 class="mc" style="font-size: 21px; font-weight: 600; color: #071b3a; line-height: 1.5">%s</h3></div><div style="margin-right: -6px">%s</div><p style="margin-top: 6px; font-size: 14px; color: #55637a; line-height: 1.7">%s</p></div>' % (en, title, table('tp', heads, rows, '#ffffff', rowbg='#f4f6f9', aria=title), note)
def yen(a, b): return '<span class="mc" style="font-size: 19px; font-weight: 600; color: #1f63b3; white-space: nowrap">%s円</span><br><span style="font-size: 13px; color: #55637a; white-space: nowrap">（税込%s円）</span>' % (a, b)
PH = [('素材', '42%'), ('料金（1本）', '38%'), ('保証', '20%')]
Bd += '<section id="price" style="padding: 88px 0; background: #ffffff"><div class="in">' + h2('セラミックは1本いくら？ 料金と保証期間', '金額は1本あたりです。治療の前に、お見積もりをお出しします。')
Bd += '<div style="display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 40px; margin-top: 40px; align-items: start">'
Bd += ptable('詰め物（インレー）の料金', 'Inlay', PH, [['セレック', yen('60,000', '66,000'), '1年'], ['エンプレス', yen('70,000', '77,000'), '2年'], ['オールジルコニア', yen('90,000', '99,000'), '3年']], '※広い範囲の詰め物（アンレー）は、各10,000円増しです。')
Bd += ptable('被せ物（クラウン）の料金', 'Crown', PH, [['セレック<br><span style="font-size: 13px; font-weight: 500">奥歯のみ</span>', yen('90,000', '99,000'), '1年'], ['エンプレス', yen('105,000', '115,500'), '2年'], ['エンプレス<br><span style="font-size: 13px; font-weight: 500">前歯</span>', yen('115,000', '126,500'), '2年'], ['オールジルコニア', yen('125,000', '137,500'), '3年'], ['ジルコニア＋セラミック', yen('150,000', '165,000'), TBD]], '土台と仮歯は別料金です。グラスファイバーコア（土台）20,000円（税込22,000円）／仮歯 1歯 3,000〜10,000円（税込3,300〜11,000円）', sub='被せ物のほかにかかる費用（土台・仮歯）')
Bd += '</div>\n'
wl = ''
for i, (n, y) in enumerate([('セレック', '1'), ('エンプレス', '2'), ('オールジルコニア', '3')]):
    top = '#1f63b3' if i == 2 else '#3d4b60'
    wl += '<li style="background: %s; border-top: 4px solid %s; padding: 22px 24px; text-align: center"><h4 class="mc" style="font-size: 19px; font-weight: 600; color: #071b3a; line-height: 1.5; margin: 0">%s</h4><p class="mc" style="margin-top: 6px; font-size: 30px; font-weight: 600; color: #1f63b3; line-height: 1.3; letter-spacing: .02em">%s年保証</p></li>' % ('#eef5fd' if i == 2 else '#f4f6f9', top, n, y)
Bd += '<div id="warranty" style="margin-top: 56px"><div style="display: flex; align-items: baseline; gap: 14px; padding-bottom: 10px"><p class="gr" style="font-style: italic; font-size: 26px; color: #1f63b3; line-height: 1.2">Warranty</p><h3 class="mc" style="font-size: 21px; font-weight: 600; color: #071b3a; line-height: 1.5">保証期間と保証の条件</h3></div><p style="font-size: 15px; color: #2c3e57">保証期間は、セレック1年、エンプレス2年、オールジルコニア3年です。</p><ul style="display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 24px; margin-top: 16px">%s</ul><div style="margin-top: 16px; border: 1px solid #c3ccd8; padding: 18px 24px; display: flex; align-items: center; gap: 16px"><p class="mc" style="font-size: 17px; font-weight: 600; color: #071b3a; flex: none">保証の条件</p><p style="font-size: 15px; color: #2c3e57">%s　条件は、医院からの回答をいただいたあとに箇条書きで掲載します。</p></div></div>\n' % (wl, TBD)
def pbox(k, alt, t, body=''):
    b = '<p style="margin-top: 8px; font-size: 15px; color: #2c3e57; line-height: 1.75">%s</p>' % body if body else ''
    ex = '' if body else ' display: flex; align-items: center; justify-content: center; text-align: center;'
    return '<li style="border: 1px solid #c3ccd8; padding: 20px 22px;%s"><h3 class="mc" style="display: flex; align-items: center; gap: 10px; font-size: 17px; font-weight: 600; color: #071b3a; line-height: 1.55"><img src="%s" alt="%s" style="width: 44px; height: 44px; object-fit: contain; display: block; flex: none"><span>%s</span></h3>%s</li>' % (ex, img(k), alt, t, b)
Bd += '<ul style="display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 16px; margin-top: 56px">%s%s</ul>\n' % (pbox('p5', 'カレンダーのアイコン', 'お支払い方法', '各種クレジットカードと、スルガ銀行のデンタルローンをご利用いただけます。'), pbox('p4', 'バリアのアイコン', '医療費控除について', '治療の内容によっては、医療費控除の対象になる場合があります。'))
Bd += '<div style="margin-top: 24px; background: #f4f6f9; padding: 18px 28px; display: flex; flex-wrap: wrap; align-items: center; justify-content: center; gap: 8px 24px; text-align: center"><img src="%s" alt="ふきだしのアイコン" style="width: 40px; height: 40px; object-fit: contain; display: block; flex: none"><p style="font-size: 15px; color: #2c3e57">ほかの診療の料金は、料金案内のページに掲載しています。</p><a href="#" style="font-size: 15px; color: #071b3a">料金案内を見る<span aria-hidden="true" style="margin-left: 6px">〉</span></a></div></div></section>\n' % img('p7')
# compare
Bd += '<section id="compare" style="padding: 88px 0; background: #eef1f5"><div class="in"><img src="%s" alt="" style="position: absolute; right: -116px; top: -88px; width: 330px; height: 412px; object-fit: cover; object-position: 70%% 30%%; -webkit-mask-image: linear-gradient(90deg, transparent, #000 45%%); mask-image: linear-gradient(90deg, transparent, #000 45%%)"><div style="position: relative">' % img('cmpbg')
Bd += h2('保険の白い歯と比べた、セラミックの違い', '見た目・変色・汚れの付きやすさなど、6項目で比べました。') + '</div>\n'
Bd += '<div style="position: relative; margin-top: 40px; margin-right: -6px">' + table('t2', [('<br>', '16%'), ('銀歯（保険）', '26%'), ('保険の白い被せ物<br>（CAD/CAM冠）', '29%'), ('セラミック（自費）', '29%')], [
 ['見た目', '金属の色', '白い。選べる色は限られる', '白く、周りの歯の色に合わせて作れる'],
 ['変色', '金属の色は変わりにくい', '年数とともに変色する場合がある', '変色しにくい'],
 ['汚れの付きやすさ', '表面に傷がつくと、汚れが付きやすくなる', 'セラミックに比べると付きやすい', '表面がなめらかで、付きにくい'],
 ['金属アレルギー', '金属を使うため、起こる場合がある', '金属を使わない', '金属を使わない'],
 ['割れにくさ', '金属のため割れにくい', '強い力で割れたり、外れたりする場合がある', '素材により異なる。強い力で割れる場合がある'],
 ['費用', '保険適用で、費用を抑えられる', '保険適用で、費用を抑えられる（使える歯に条件あり）', '自費診療。詰め物 66,000円〜／被せ物 99,000円〜（税込・1本）'],
], '#eef1f5', hl=3, aria='銀歯・保険の白い被せ物・セラミックの比較') + '</div>\n'
Bd += '<div style="margin-top: 20px; display: flex; align-items: center; justify-content: center; gap: 12px; background: #ffffff; padding: 12px 16px"><img src="%s" alt="ふきだしのアイコン" style="width: 40px; height: 40px; object-fit: contain; display: block; flex: none"><p style="font-size: 16px; color: #2c3e57">保険の治療には、費用を抑えられる良さがあります。ご希望と歯の状態に合わせてお選びいただけます。</p></div>\n' % img('p7')
Bd += btn('保険の白い被せ物（CAD/CAM冠）について詳しく見る →') + '</div></section>\n'
# flow
def step(n, t, body, k, slot=''):
    media = '<img src="%s" alt="" style="width: 100%%; height: 200px; object-fit: cover; display: block">' % img(k) if k else '<div data-picture-slot style="width: 100%%; height: 200px; background: #dfe7f1; color: #55637a; font-size: 14px; display: flex; align-items: center; justify-content: center">%s</div>' % slot
    col = '#8f6c1e' if n == 6 else '#1f4e8c'
    return '<li style="background: #ffffff; box-shadow: 0 6px 18px rgba(7,27,58,.1)">%s<div style="display: flex; flex-direction: column; align-items: flex-start; gap: 10px; margin-top: -26px; padding: 0 20px; position: relative"><span class="gr" style="font-style: italic; font-size: 26px; line-height: 1; color: #ffffff; background: %s; padding: 8px 12px 4px; letter-spacing: .06em">STEP %d</span><h3 class="mc" style="font-size: 19px; font-weight: 600; color: #071b3a; line-height: 1.5">%s</h3></div><p style="padding: 10px 20px 24px; font-size: 15px; color: #2c3e57; line-height: 1.8">%s</p></li>' % (media, col, n, t, body)
st = step(1, '相談・検査', 'お悩みやご希望を伺い、レントゲン検査などでお口の状態を確認します。', 'flow02')
st += step(2, '治療の説明と見積もり', '大画面モニターやiPadで歯の状態をお見せしながら治療内容をご説明し、お見積もりをお出しします。', 'flow01')
st += step(3, '虫歯や根の治療（必要な場合）', '虫歯や、根の中に問題がある場合は、先にその治療を行います。', 's3')
st += step(4, '歯の形を整えて型取り・仮歯', '詰め物・被せ物が入るように歯の形を整えて、型を取ります。出来上がるまでは、仮歯で過ごしていただきます。', 's4')
st += step(5, '装着と調整', '出来上がった詰め物・被せ物を装着し、かみ合わせを調整します。', 'flow06')
st += step(6, '定期検診', '装着後は定期検診で、詰め物・被せ物と歯ぐきの状態を確認します。', 's6')
Bd += '<section id="flow" style="padding: 88px 0; background: #ffffff"><div class="in">' + h2('セラミック治療の流れ', 'ご相談から装着後の定期検診まで、6つの段階で進めます。', 'flowicon')
Bd += '<ol style="display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 28px; margin-top: 44px">%s</ol>\n' % st
Bd += '<div style="margin-top: 32px; display: flex; align-items: center; justify-content: center; gap: 12px; background: #f4f6f9; padding: 12px 16px"><p style="font-size: 16px; color: #2c3e57">通院回数と期間の目安：%s</p></div>\n' % TBD
Bd += '</div></section>\n'

# ---------------- Board C ----------------
def rcard(col, tri, title, inner):
    return '<div style="position: relative; background: #ffffff; box-shadow: 0 8px 22px rgba(7,27,58,.07); padding: 24px 0 28px"><span aria-hidden="true" style="position: absolute; left: 14px; top: 10px; width: 102px; height: 102px; background: %s; clip-path: polygon(0 0, 100%% 0, 0 100%%)"></span><h3 class="mc" style="position: relative; background: %s; color: #ffffff; text-align: center; font-size: 20px; font-weight: 500; letter-spacing: .12em; padding: 13px 12px; line-height: 1.5">%s</h3><div style="position: relative; padding: 22px 28px 0">%s</div></div>' % (tri, col, title, inner)
rl = ''.join('<li style="display: flex; align-items: flex-start; gap: 10px; font-size: 16px; color: #2c3e57; line-height: 1.75; padding: 10px 0; border-bottom: 1px dotted #9aa6b8"><span aria-hidden="true" style="flex: none; width: 8px; height: 8px; background: #3d4b60; margin-top: 10px"></span><span>%s</span></li>' % t for t in ['歯を削る必要があります。', '治療後に、一時的にしみる場合があります。', '強い力がかかると、欠けたり割れたりする場合があります。', '被せ物のふちが、虫歯や歯周病になる場合があります。'])
kl = ''.join('<li style="display: flex; align-items: flex-start; gap: 10px; font-size: 16px; color: #2c3e57; line-height: 1.75; padding: 10px 0; border-bottom: 1px dotted #9aa6b8">%s<span>%s</span></li>' % (CHECK.replace('#1f63b3', '#8f6c1e').replace('style="flex: none"', 'style="flex: none; margin-top: 3px"'), t) for t in ['歯ぎしりや食いしばりのある方には、就寝時のマウスピースをおすすめしています。', '装着後は定期検診で、詰め物・被せ物の状態を確認します。'])
C = '<section id="risk" style="padding: 88px 0; background: #eef1f5"><div class="in">' + h2('セラミックのデメリットと、長持ちさせるために', '治療を受ける前に知っておいていただきたいことを、まとめました。')
C += '<div style="display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 32px; margin-top: 44px; align-items: stretch">%s%s</div>\n' % (rcard('#071b3a', '#c9ced8', 'リスク・副作用', '<ul>%s</ul>' % rl), rcard('#987621', '#e6dcc3', '長く使うために', '<ul>%s</ul>' % kl))
C += '</div></section>\n'
def qa(q, a):
    return '<details open="" style="background: #f4f6f9"><summary style="display: flex; align-items: center; gap: 12px; padding: 16px 24px; min-height: 56px"><span class="gr" style="flex: none; color: #ffffff; background: #071b3a; width: 36px; height: 36px; display: flex; align-items: center; justify-content: center; font-size: 20px; line-height: 1">Q</span><h3 class="mc" style="flex: 1 1 auto; font-size: 18px; font-weight: 600; color: #071b3a; line-height: 1.5">%s</h3></summary><div style="padding: 0 24px 20px 72px; font-size: 15px; color: #2c3e57; line-height: 1.85"><p>%s</p></div></details>' % (q, a)
qs = qa('セラミックとジルコニア、どちらがいいですか？', '見た目の透明感を大事にする場合はセラミック（エンプレス）、割れにくさを大事にする場合はジルコニアが目安です。歯の場所とかむ力を確認したうえでご提案します。<a href="#" style="color: #1f63b3">種類と選び方を見る →</a>')
qs += qa('銀歯を1本だけセラミックに替えられますか', 'はい、1本から替えられます。周りの歯の色に合わせて作ります。')
qs += qa('セラミックは割れますか？ 割れたらどうなりますか？', '強い力がかかると、割れる場合があります。保証期間内の対応：%s　<a href="#" style="color: #1f63b3">保証期間と保証の条件を見る →</a>' % TBD)
qs += qa('通院は何回くらいですか', '詰め物と被せ物、それぞれの回数の目安：' + TBD)
qs += qa('他院で入れた被せ物のやり替えはできますか', 'はい、できます。被せ物を外したあとに、虫歯や根の治療が必要になる場合があります。<a href="#" style="color: #1f63b3">根管治療について →</a>')
qs += qa('神経を取った歯にもセラミックは入れられますか', 'はい、入れられます。土台（グラスファイバーコア）を立ててから被せます。根の状態によっては、先に根の治療を行います。<a href="#" style="color: #1f63b3">根管治療について →</a>')
qs += qa('保険は使えますか', 'セラミック治療は自費診療です。保険の白い被せ物をご希望の場合は、CAD/CAM冠のページをご覧ください。<a href="#" style="color: #1f63b3">CAD/CAM冠について →</a>')
C += '<section id="faq" style="padding: 88px 0; background: #ffffff"><div class="in">' + h2('セラミック治療のよくあるご質問', 'ご予約の前によくいただくご質問をまとめました。', 'faqicon')
C += '<div style="display: flex; flex-direction: column; gap: 12px; margin: 40px auto 0; max-width: 920px">%s</div>\n' % qs
C += '</div></section>\n'
def oth(t, body, link, k=None, last=False):
    arrow = '' if last else '<span aria-hidden="true" style="display: none"></span>'
    media = '<figure style="background: #f4f6f9; padding: 12px"><img src="%s" alt="%sの治療前後" style="width: 100%%; height: auto; display: block"></figure>' % (img(k), t)
    return '<li style="position: relative; background: #ffffff; box-shadow: 0 6px 18px rgba(7,27,58,.06)"><h3 class="mc" style="background: #1f63b3; color: #ffffff; text-align: center; font-size: 19px; font-weight: 600; padding: 12px 10px; letter-spacing: .04em; line-height: 1.5">%s</h3><div style="padding: 18px 22px 24px">%s<p style="margin-top: 12px; font-size: 15px; color: #2c3e57; line-height: 1.8">%s</p>%s</div></li>' % (t, media, body, tlink(link))
C += '<section id="other" style="padding: 88px 0; background: #eef1f5"><div class="in">' + h2('前歯の色・形・すき間には、<span style="display: inline-block">削る量の少ない</span><span style="display: inline-block">方法もあります</span>', '被せ物のほかにも、前歯の見た目を整える方法があります。')
C += '<ul style="display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 40px; margin-top: 48px">%s%s%s</ul></div></section>\n' % (
 oth('ラミネートベニア', '歯の表面を薄く削り、セラミックの薄い板を貼り付ける治療です。削る量が少なく、変色した歯などに向いています。', 'ラミネートベニアについて', 'olam'),
 oth('ダイレクトボンディング', '歯の色に近い樹脂を、歯に直接盛って形を整える治療です。', 'ダイレクトボンディングについて', 'odir'),
 oth('ホワイトニング', '薬剤を使って、ご自身の歯を白くする治療です。', 'ホワイトニングについて', 'owhi', last=True))
def rt(k, alt, t):
    return '<li class="mc" style="background: #ffffff; text-align: center; padding: 18px 10px 20px; font-size: 19px; font-weight: 600; color: #071b3a; line-height: 1.5; border-bottom: 3px solid #1f63b3; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 8px"><img src="%s" alt="%s" style="width: 56px; height: 56px; object-fit: contain; display: block; flex: none"><span>%s</span></li>' % (img(k), alt, t)
ck = ''.join('<li style="display: flex; align-items: center; gap: 8px; font-size: 15px; color: #2c3e57; line-height: 1.6">%s%s</li>' % (CHECK, t) for t in ['金属を使わないメタルフリー治療', '治療の前にお見積もりをご提示', '根管治療から被せ物まで同じ医院で', 'クレジットカード・デンタルローン対応'])
C += '''<section id="reserve" style="background: #ffffff; padding: 88px 0 0">
<div style="display: flex; max-width: 1440px; margin: 0 auto"><div style="flex: 0 0 auto; padding: 0 56px 20px max(24px, calc((100%% - 1160px) / 2))"><h2 class="mc" style="font-size: 34px; font-weight: 500; letter-spacing: .12em; line-height: 1.7; color: #071b3a; writing-mode: vertical-rl; white-space: nowrap">セラミック治療の<span style="color: #1f63b3">ご相談</span>｜<br><span style="font-size: .68em">気になる歯が<span style="text-combine-upright: all">1</span>本でも、<br>まずは見積もりから</span></h2></div><div style="flex: 1 1 0; min-width: 0; position: relative"><div style="position: absolute; inset: 0; background: radial-gradient(circle at 78%% 50%%, #1f3f75 0%%, #0b2246 45%%, #071b3a 80%%)"></div><img src="%s" alt="" style="position: absolute; right: 0; top: 0; width: 58%%; height: 100%%; object-fit: cover; object-position: 60%% 30%%; -webkit-mask-image: linear-gradient(90deg, transparent, #000 55%%); mask-image: linear-gradient(90deg, transparent, #000 55%%); opacity: .9"><div style="position: relative; padding: 56px 64px; color: #ffffff; display: flex; flex-direction: column; gap: 18px; max-width: 780px"><p class="mc" style="font-size: 24px; line-height: 1.7; letter-spacing: .06em">三宮でセラミック治療をご検討中の方は<br><span style="color: #e3c98a">神戸三宮アステオ歯科</span>へ</p>
<p style="font-size: 16px; line-height: 1.9; color: #e8eef6">気になる歯が1本でも、ご相談いただけます。</p></div></div></div>
<div style="background: #eef1f5; padding: 56px 0 64px"><div class="in">
<ul style="display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 16px">%s%s%s</ul>
<div style="margin-top: 24px; background: #ffffff; padding: 24px 32px; display: grid; grid-template-columns: 380px minmax(0, 1fr); gap: 12px 24px; align-items: center"><h3 class="mc" style="display: flex; align-items: center; justify-content: flex-start; gap: 10px; font-size: 19px; font-weight: 600; color: #071b3a; line-height: 1.5"><span>見積もりを見てから、受けるかどうかを決められます</span></h3><ul style="display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 6px">%s</ul></div>
<div style="margin-top: 40px; text-align: center"><h3 class="mc" style="font-size: 26px; font-weight: 500; letter-spacing: .08em; color: #071b3a; line-height: 1.5">ご予約・ご相談はお気軽に</h3><p style="margin-top: 8px; font-size: 16px; color: #2c3e57">歯の状態を拝見したうえで、素材と費用をご説明します。</p></div>
<div style="display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 12px; max-width: 760px; margin: 20px auto 0">%s%s</div>
</div></div>
</section>
''' % (img('ncta'), rt('train', '電車のアイコン', 'JR三ノ宮駅<br>西口すぐ'), rt('talk', 'カウンセリングのアイコン', '見積もりを見てから<br>決められる'), rt('ctooth', '歯のアイコン', '歯をできるだけ<br>削らない・抜かない'), ck, WEB, telb())
C += '''<section style="background: #071b3a; color: #ffffff; padding: 48px 0"><div class="in" style="display: grid; grid-template-columns: minmax(0, 1.1fr) minmax(0, 1fr) minmax(0, .8fr); gap: 40px; align-items: center">
<div><div style="display: inline-block; background: #ffffff; padding: 8px 14px"><img src="%s" alt="神戸三宮アステオ歯科" style="height: 36px; width: auto; display: block"></div><p class="mc" style="margin-top: 14px; font-size: 22px; letter-spacing: .08em; line-height: 1.5">前歯の差し歯も、奥歯の銀歯も。<br>自然な白さのセラミックに</p><p style="margin-top: 6px; font-size: 15px; color: #c3d0e2; line-height: 1.8">素材・料金・保証をご説明したうえで、<br>納得いただいてから治療を始めます。</p></div>
<div style="display: flex; flex-direction: column; gap: 10px">%s%s</div>
<div style="border-left: 1px solid rgba(255,255,255,.3); padding-left: 32px"><span style="flex: none; width: 48px; height: 48px; display: flex; margin: 0 0 10px; align-items: center; justify-content: center"><img src="%s" alt="電車のアイコン" style="width: 36px; height: 36px; object-fit: contain; display: block"></span><p class="mc" style="font-size: 20px; line-height: 1.5">JR三ノ宮駅<br><span style="color: #e3c98a">西口すぐ</span></p><p style="margin-top: 8px; font-size: 15px; color: #c3d0e2; line-height: 1.8">JR三ノ宮駅西口すぐ。<br>月・火・水・金は19時まで診療</p></div>
</div></section>
<div style="background: #ffffff; padding: 32px 0"><div class="in" style="display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 16px"><img src="%s" alt="神戸三宮アステオ歯科のアクセスマップ" style="width: 100%%; height: 300px; object-fit: cover; display: block; border: 1px solid #e1e8f2"><img src="%s" alt="神戸三宮アステオ歯科の院内" style="width: 100%%; height: 300px; object-fit: cover; display: block"></div></div>
<div style="background: #f4f6f9; padding: 18px 0"><div class="in" style="display: flex; flex-wrap: wrap; gap: 4px 28px; font-size: 14px; color: #3d4b60; justify-content: center; text-align: center"><p>10:00〜13:30 / 15:00〜19:00</p><p>休診日：木曜・日曜・祝日</p><p>月曜日=10:00〜15:00 / 17:00〜19:00</p><p>土曜日=9:00～12:30 / 14:00～18:00</p></div></div>
<footer style="background: #071b3a; color: #c3d0e2; padding: 20px 0 20px; border-top: 1px solid rgba(255,255,255,.12)"><div class="in" style="display: flex; flex-wrap: wrap; justify-content: space-between; gap: 6px 24px; font-size: 13px; text-align: center"><p>医療法人社団明星会 神戸三宮アステオ歯科｜〒650-0021神戸市中央区三宮町1-7-19 北星ビル5F</p><p>© KOBE SANNOMIYA ASTEO DENTAL CLINIC</p></div></footer>
''' % (img('logo'), telb('#ffffff', '#071b3a'), WEB, img('train'), img('map'), img('room'))

heights = json.load(open(os.path.join(OUT, 'heights.json'))) if os.path.exists(os.path.join(OUT, 'heights.json')) else {}
boards = [('Main', 'PC版① ヘッダー〜症例｜セラミック治療ページ デザインカンプ', A, 'PC版（1440px）① ヘッダー〜症例'),
          ('PC2', 'PC版② 種類と選び方〜治療の流れ｜セラミック治療ページ デザインカンプ', Bd, 'PC版（1440px）② 種類と選び方〜治療の流れ'),
          ('PC3', 'PC版③ リスク・副作用〜フッター｜セラミック治療ページ デザインカンプ', C, 'PC版（1440px）③ リスク・副作用〜フッター')]
os.makedirs(os.path.join(OUT, 'project'), exist_ok=True)
os.makedirs(os.path.join(OUT, 'prev'), exist_ok=True)
cj = {"v": 3, "createdOnFiles": {"v": 1, "at": "2026-12-22T07:00:00Z"}, "title": "セラミック治療ページ デザインカンプ｜神戸三宮アステオ歯科", "launch": {"view": "canvas"}, "pages": [], "boards": {}, "order": [], "notes": {"row-pc": {"x": 0, "y": -300, "text": "セラミック治療ページ PC版 1440px", "kind": "title1", "maxW": 4480}}, "designSystems": []}
x = 0
for name, title, body, bt in boards:
    h = heights.get(name, 7000)
    html = HEAD % title + body + FOOT % h
    open(os.path.join(OUT, 'project', name + '.dc.html'), 'w', encoding='utf-8', newline='\n').write(html)
    p = html.replace('<script src="./support.js"></script>', '').replace('<x-dc>', '').replace('</x-dc>', '').replace('<helmet>', '').replace('</helmet>', '')
    p = re.sub(r'<script type="text/x-dc".*?</script>', '', p, flags=re.S).replace('/_blob/', 'img/')
    open(os.path.join(OUT, 'prev', name + '.html'), 'w', encoding='utf-8', newline='\n').write(p)
    cj['boards'][name + '.dc.html'] = {"x": x, "y": 0, "w": 1440, "h": h, "title": bt}
    cj['order'].append(name + '.dc.html')
    x += 1520
    print(name, len(html))
open(os.path.join(OUT, 'project', 'canvas.json'), 'w', encoding='utf-8', newline='\n').write(json.dumps(cj, ensure_ascii=False, indent=2))
