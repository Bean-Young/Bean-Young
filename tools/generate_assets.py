"""Generate the three navigation badges as editable SVG. Stdlib only."""
from pathlib import Path
import html

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / 'assets'
ASSETS.mkdir(exist_ok=True)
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
print('Generated 3 navigation badges.')
