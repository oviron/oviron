"""Builds the README banner (1920x600) and the link preview (1280x640) of a repository.

uv run --with pillow build.py [name ...]     needs Playwright's headless Chromium; fonts download themselves
"""
import json,subprocess,pathlib,sys,glob,html,urllib.request
from PIL import Image
S=pathlib.Path(__file__).resolve().parent; F=pathlib.Path.home()/'.cache/oviron-brand'; F.mkdir(parents=True,exist_ok=True)
for f,u in (('Inter.woff2','https://github.com/rsms/inter/raw/v4.1/docs/font-files/InterVariable.woff2'),('JBM.ttf','https://github.com/JetBrains/JetBrainsMono/raw/v2.304/fonts/variable/JetBrainsMono%5Bwght%5D.ttf')):
    if not (F/f).is_file(): urllib.request.urlretrieve(u,F/f)
 B=json.load(open(S/'brand.json')); names=sys.argv[1:] or [n for n in B]
SH=glob.glob(str(pathlib.Path.home()/'Library/Caches/ms-playwright/chromium_headless_shell-*/*/*headless*shell'))[0]
M=(S/'mark.svg').read_text()
def page(b,art,w,h,k):
    title,sub,line,acc,bg=b['t'],b['s'],b['m'],b['c'],b['bg']; ts=b.get('ts',1)
    return f'''<!doctype html><meta charset=utf-8><style>
@font-face{{font-family:Inter;src:url(file://{F}/Inter.woff2);font-weight:100 900}}
@font-face{{font-family:JBM;src:url(file://{F}/JBM.ttf);font-weight:100 800}}
*{{margin:0;box-sizing:border-box}}body{{width:{w}px;height:{h}px;overflow:hidden;background:{bg};color:#F4F6FA;font-family:Inter;font-feature-settings:"ss03","cv11"}}
.a{{position:absolute;top:0;bottom:0;right:0;left:{b.get('shift',0) if h==600 else 12}%;background:url(file://{art}) {b.get('pos','right center')}/cover}}
.g{{position:absolute;inset:0;background:linear-gradient(90deg,{bg} 0%,{bg}F2 28%,{bg}99 46%,{bg}00 64%)}}
.t{{position:absolute;left:{120*k}px;top:50%;transform:translateY(-50%);width:{w*(.6 if h==600 else .46)}px}}
.o{{display:flex;align-items:center;gap:{16*k}px;font-size:{26*k}px;font-weight:500;color:#C6CDD8}}.o svg{{width:{44*k}px;height:{44*k}px}}
h1{{font-size:{112*k*ts}px;line-height:1.02;font-weight:750;letter-spacing:-.035em;margin:{30*k}px 0 {24*k}px;{'white-space:nowrap' if h==600 else 'text-wrap:balance'}}}
p{{font-size:{36*k}px;line-height:1.35;font-weight:450;color:#D5DAE3;max-width:{(1000 if h==600 else 470)*k}px;text-wrap:balance}}
.m{{font-family:JBM;font-size:{24*k}px;font-weight:500;color:{acc};margin-top:{34*k}px}}</style>
<div class=a></div><div class=g></div><div class=t><div class=o>{M}<span>{b.get('org','oviron')}</span></div><h1>{html.escape(title)}</h1><p>{html.escape(sub)}</p><div class=m>{html.escape(line)}</div></div>'''
for n in names:
    b=B[n]; art=S/'art'/f'{n}.jpg'
    if not art.is_file(): print(n,'has no art'); continue
    for kind,w,h,k in(('banner',1920,600,1),('social',1280,640,.84)):
        f=S/f'{kind}-{n}.html'; f.write_text(page(b,art,w,h,k)); p=S/f'{kind}-{n}.png'
        subprocess.run([SH,'--headless','--disable-gpu','--hide-scrollbars','--allow-file-access-from-files',f'--window-size={w},{h}',f'--screenshot={p}',f'file://{f}'],check=True,capture_output=True)
        Image.open(p).convert('RGB').save(S/f'{kind}-{n}.jpg',quality=88,optimize=True,progressive=True,subsampling=0); p.unlink(); f.unlink()
    print(n)
