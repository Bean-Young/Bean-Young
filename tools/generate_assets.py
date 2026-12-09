"""Generate original, self-hosted profile artwork. Requires Pillow."""
from pathlib import Path
import math
import html
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / 'assets'
ASSETS.mkdir(exist_ok=True)
W, H = 1200, 300
FONT = '/System/Library/Fonts/Supplemental/Arial.ttf'
BOLD = '/System/Library/Fonts/Supplemental/Arial Bold.ttf'
MONO = '/System/Library/Fonts/Menlo.ttc'

def font(size, bold=False, mono=False):
    return ImageFont.truetype(MONO if mono else BOLD if bold else FONT, size)

def header(t):
    im = Image.new('RGB', (W, H), '#fafaff')
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((1, 1, W-2, H-2), radius=28, fill='#fafaff', outline='#e5e3f4', width=2)
    d.ellipse((820, -105, 1260, 345), fill='#efebff')
    d.ellipse((1030, 180, 1270, 420), fill='#ffe8d8')
    d.text((56, 35), 'HELLO, I’M', font=font(17, bold=True), fill='#7f679d')
    d.text((51, 69), 'Yuezhe Yang', font=font(69, bold=True), fill='#34314f')
    d.text((56, 155), 'aka YoungBean', font=font(24), fill='#b46649')
    d.text((56, 222), 'Biomedical AI · Multimodal learning · 3D imaging', font=font(21), fill='#5c607b')
    # Biomedical AI: cell membrane, nucleus, molecular connections, and DNA.
    bob=round(3*math.sin(2*math.pi*t))
    cx,cy=971,146+bob
    d.ellipse((cx-78,cy-78,cx+78,cy+78),fill='#e3f4ef',outline='#83b4a9',width=3)
    d.ellipse((cx-68,cy-68,cx+68,cy+68),outline='#b7d6cc',width=2)
    nr=29+round(2*math.sin(2*math.pi*t))
    d.ellipse((cx-nr,cy-nr,cx+nr,cy+nr),fill='#d8c9f1',outline='#9c85c0',width=2)
    d.text((cx-12,cy-9),'AI',font=font(18,bold=True),fill='#665187')
    nodes=[(936,99),(1003,100),(1025,153),(992,194),(928,178),(919,132)]
    for i,(x,y) in enumerate(nodes):
        y+=bob
        px,py=nodes[(i+1)%len(nodes)]
        d.line((x,y,px,py+bob),fill='#b2d2c8',width=2)
        distance=math.hypot(x-cx,y-cy)
        d.line((x,y,cx+(x-cx)*nr/distance,cy+(y-cy)*nr/distance),fill='#c8d6dc',width=1)
        d.ellipse((x-6,y-5,x+6,y+5),fill='#f7cdad',outline='#cba285',width=1)
    # A gently turning DNA double helix.
    left=[];right=[]
    for i in range(71):
        y=84+i*2
        offset=18*math.sin(i/70*math.pi*4+t*math.pi*2)
        left.append((837+offset,y))
        right.append((837-offset,y))
        if i%7==0:
            d.line((837-offset,y,837+offset,y),fill='#c7b9df',width=2)
    d.line(left,fill='#9a80bf',width=3)
    d.line(right,fill='#d8a17b',width=3)
    # Additional molecular nodes give the illustration an AI / biology context.
    molecular=[(1095,70),(1127,91),(1091,115)]
    d.line(molecular+[molecular[0]],fill='#b29ad1',width=2)
    for x,y in molecular:
        d.ellipse((x-5,y-5,x+5,y+5),fill='#f5efff',outline='#a28bc1',width=2)
    d.rounded_rectangle((1090,179,1102,213),radius=3,fill='#dca37b')
    d.rounded_rectangle((1079,190,1113,202),radius=3,fill='#dca37b')
    return im

frames = [header(i/64) for i in range(64)]
frames[0].save(ASSETS/'header-biomedical-still.png', optimize=True)
# One common palette avoids flicker between GIF frames.
palette = frames[0].quantize(colors=128)
frames = [im.quantize(palette=palette, dither=Image.Dither.NONE) for im in frames]
frames[0].save(ASSETS/'header-biomedical.gif', save_all=True, append_images=frames[1:], duration=85, loop=0, optimize=True, disposal=1)

ICONS = {
 'website':'<circle cx="12" cy="12" r="8"/><path d="M4 12h16M12 4c-5 5-5 11 0 16 5-5 5-11 0-16Z"/>',
 'scholar':'<path d="m2 9 10-5 10 5-10 5-10-5Zm4 3v5c4 3 8 3 12 0v-5M22 9v8"/>',
 'email':'<rect x="3" y="5" width="18" height="14" rx="3"/><path d="m4 7 8 6 8-6"/>',
 'medical-vlms':'<rect x="3" y="4" width="18" height="14" rx="3"/><path d="M8 21h8M12 18v3M8 11h8M12 7v8"/>',
 '3d-imaging':'<path d="m12 2 9 5v10l-9 5-9-5V7l9-5Zm0 10v10M3 7l9 5 9-5M7 5l10 5"/>',
 'trustworthy-ai':'<path d="m12 2 8 4v6c0 5-8 10-8 10S4 17 4 12V6l8-4Zm-4 9 3 3 5-6"/>',
 'python':'<path d="M7 12H4V7c0-3 4-4 8-4s6 1 6 4v5H7v5c0 3 4 4 8 4s5-2 5-5v-4h-3M7 12V7M6 12v5M10 6h.1M14 18h.1"/>',
 'pytorch':'<path d="M8 4C-1 10 4 22 12 22c9 0 13-11 6-17M12 2v10"/><circle cx="18" cy="3" r="1"/>',
 'medical-imaging':'<path d="M5 3h14v18H5zM8 12h2l2-5 2 10 2-5h2"/>',
 'open-research':'<path d="M12 6c-4-4-9-3-9-3v16s5-1 9 3c4-4 9-3 9-3V3s-5-1-9 3Zm0 0v16"/>',
}
badges = [
 ('website','Website','#0e7490','#ecfeff',142),
 ('scholar','Scholar','#6d28d9','#f5f3ff',142),
 ('email','Say hello','#b45309','#fff7ed',150),

]
for key, label, fg, bg, width in badges:
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="42" viewBox="0 0 {width} 42"><rect x=".5" y=".5" width="{width-1}" height="41" rx="12" fill="{bg}" stroke="{fg}" stroke-opacity=".18"/><g transform="translate(12 9)" fill="none" stroke="{fg}" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round">{ICONS[key]}</g><text x="45" y="26" font-family="Arial,Helvetica,sans-serif" font-size="16" font-weight="600" fill="{fg}">{html.escape(label)}</text></svg>'''
    (ASSETS/f'{key}.svg').write_text(svg)
print('Generated animated header, reduced-motion still, and 3 navigation badges.')
