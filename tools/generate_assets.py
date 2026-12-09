"""Generate original, self-hosted profile artwork. Requires Pillow."""
from pathlib import Path
import math
import html
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / 'assets'
ASSETS.mkdir(exist_ok=True)
W, H = 1200, 340
NAVY = '#101c35'
TEAL = '#67e8ce'
BLUE = '#94bfff'
CORAL = '#ffb38f'
WHITE = '#f3f7ff'
FONT = '/System/Library/Fonts/Supplemental/Arial.ttf'
BOLD = '/System/Library/Fonts/Supplemental/Arial Bold.ttf'
MONO = '/System/Library/Fonts/Menlo.ttc'

def font(size, bold=False, mono=False):
    return ImageFont.truetype(MONO if mono else BOLD if bold else FONT, size)

def header(t):
    im = Image.new('RGB', (W, H), NAVY)
    d = ImageDraw.Draw(im)
    for x in range(20, W, 28):
        for y in range(20, H, 28):
            d.ellipse((x, y, x+2, y+2), fill='#233149')
    d.rounded_rectangle((32, 27, W-32, H-27), radius=25, outline='#34415a', width=2)
    d.rounded_rectangle((64, 53, 274, 85), radius=16, fill='#1b3d45')
    d.ellipse((78, 65, 85, 72), fill=TEAL)
    d.text((97, 60), 'HELLO, SCIENCE WORLD', fill=TEAL, font=font(14, mono=True))
    d.text((62, 105), 'Yuezhe Yang', font=font(65, bold=True), fill=WHITE)
    d.text((65, 187), 'aka YoungBean', font=font(23), fill=CORAL)
    d.text((65, 245), 'MEDICAL AI  /  MULTIMODAL LEARNING  /  3D IMAGING', font=font(17, mono=True), fill='#bccce2')
    d.line((65, 294, 558, 294), fill='#3d526b', width=2)
    d.line((65, 294, 145, 294), fill=TEAL, width=4)
    # A friendly research robot, orbiting evidence points, and a 3D voxel.
    cx, cy = 958, 166
    for r in [107, 132]:
        d.ellipse((cx-r, cy-r*.65, cx+r, cy+r*.65), outline='#334660', width=2)
    colors = [TEAL, BLUE, CORAL]
    for j in range(9):
        a = 2*math.pi*(j/9+t)
        r = 132 if j%2 else 107
        x, y = cx+math.cos(a)*r, cy+math.sin(a)*r*.65
        d.ellipse((x-5, y-5, x+5, y+5), fill=colors[j%3])
    dy = round(4*math.sin(2*math.pi*t))
    d.rounded_rectangle((895, 124+dy, 1021, 222+dy), radius=24, fill='#e9f5ff')
    d.rounded_rectangle((908, 141+dy, 1008, 192+dy), radius=14, fill='#223a52')
    d.line((957, 125+dy, 957, 104+dy), fill='#d8effb', width=5)
    d.ellipse((950, 94+dy, 965, 109+dy), fill=CORAL)
    if .40 < t < .46:
        d.line((930, 164+dy, 945, 164+dy), fill=TEAL, width=4)
        d.line((972, 164+dy, 987, 164+dy), fill=TEAL, width=4)
    else:
        for x in [937, 979]:
            d.rounded_rectangle((x-5, 156+dy, x+5, 172+dy), radius=5, fill=TEAL)
    d.arc((945, 171+dy, 972, 185+dy), 10, 170, fill=TEAL, width=3)
    d.text((931, 200+dy), 'AI', font=font(16, bold=True), fill='#254b61')
    d.line((879, 154+dy, 893, 154+dy), fill=BLUE, width=7)
    d.line((1023, 154+dy, 1038, 154+dy), fill=BLUE, width=7)
    # Quiet mathematical doodles keep the motion related to the research.
    d.line([(794, 73),(816,60),(838,73),(816,86),(794,73),(794,99),(816,112),(838,99),(838,73)], fill=BLUE, width=2)
    d.line([(816,86),(816,112)], fill=BLUE, width=2)
    d.text((814, 254), 'ideas', font=font(15, mono=True), fill=TEAL)
    d.line((876, 266, 907, 266), fill='#5b7594', width=2)
    d.text((921, 254), 'code', font=font(15, mono=True), fill=BLUE)
    d.line((973, 266, 1004, 266), fill='#5b7594', width=2)
    d.text((1018, 254), 'care', font=font(15, mono=True), fill=CORAL)
    return im

frames = [header(i/64) for i in range(64)]
frames[0].save(ASSETS/'header-still.png', optimize=True)
# One common palette avoids flicker between GIF frames.
palette = frames[0].quantize(colors=128)
frames = [im.quantize(palette=palette, dither=Image.Dither.NONE) for im in frames]
frames[0].save(ASSETS/'header.gif', save_all=True, append_images=frames[1:], duration=85, loop=0, optimize=True, disposal=1)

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
 ('medical-vlms','Medical VLMs','#0e7490','#ecfeff',192),
 ('3d-imaging','3D imaging','#6d28d9','#f5f3ff',170),
 ('trustworthy-ai','Trustworthy AI','#b45309','#fff7ed',204),
 ('python','Python','#23619d','#eff6ff',136),
 ('pytorch','PyTorch','#b74a23','#fff5f0',146),
 ('medical-imaging','Medical imaging','#0e7490','#ecfeff',226),
 ('open-research','Open research','#6d28d9','#f5f3ff',208),
]
for key, label, fg, bg, width in badges:
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="42" viewBox="0 0 {width} 42"><rect x=".5" y=".5" width="{width-1}" height="41" rx="12" fill="{bg}" stroke="{fg}" stroke-opacity=".18"/><g transform="translate(12 9)" fill="none" stroke="{fg}" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round">{ICONS[key]}</g><text x="45" y="26" font-family="Arial,Helvetica,sans-serif" font-size="16" font-weight="600" fill="{fg}">{html.escape(label)}</text></svg>'''
    (ASSETS/f'{key}.svg').write_text(svg)
print('Generated animated header, reduced-motion still, and 10 icon badges.')
