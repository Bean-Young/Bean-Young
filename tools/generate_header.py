"""Draw the profile banner as editable SVG. Python stdlib only; no raster assets."""
from pathlib import Path
from math import cos, sin, pi

OUT = Path(__file__).resolve().parents[1] / 'assets' / 'header-biomedical.svg'

def point(t, v):
    """Project a continuous Möbius surface into the banner's right-hand panel."""
    radius = 98
    x = (radius + v*cos(t/2))*cos(t)
    y = (radius + v*cos(t/2))*sin(t)
    z = v*sin(t/2)
    a, b = -.52, -.45
    y, z = y*cos(a)-z*sin(a), y*sin(a)+z*cos(a)
    x, z = x*cos(b)+z*sin(b), -x*sin(b)+z*cos(b)
    a = -.22
    x, y = x*cos(a)-y*sin(a), x*sin(a)+y*cos(a)
    return 973+x*1.30, 151-y*1.15, z

def path(points, close=False):
    return 'M'+' L'.join(f'{x:.2f},{y:.2f}' for x,y,*_ in points)+(' Z' if close else '')

faces = []
for i in range(96):
    t0, t1 = i*2*pi/96, (i+1)*2*pi/96
    for j in range(8):
        v0, v1 = -39+j*78/8, -39+(j+1)*78/8
        points = [point(t0,v0),point(t1,v0),point(t1,v1),point(t0,v1)]
        depth = sum(p[2] for p in points)/4
        # The surface blends cool biological tones into a lavender network.
        mix = (sin((t0+t1)/2)+1)/2
        rgb = tuple(round(a+(b-a)*mix) for a,b in zip((181,222,219),(206,191,238)))
        faces.append((depth,f'<path d="{path(points,True)}" fill="rgb{rgb}" fill-opacity=".48"/>'))

surface = ''.join(fragment for _,fragment in sorted(faces))
for j in range(9):
    points = [point(i*2*pi/192,-39+j*78/8) for i in range(193)]
    surface += f'<path d="{path(points)}" fill="none" stroke="url(#mesh)" stroke-opacity=".48" stroke-width=".8"/>'
for i in range(0,96,3):
    points = [point(i*2*pi/96,-39+j*78/16) for j in range(17)]
    surface += f'<path d="{path(points)}" fill="none" stroke="#a697ca" stroke-opacity=".28" stroke-width=".7"/>'

# Molecular connections share the surface's coordinates rather than floating as clip art.
nodes = [point(t*pi,v) for t,v in [(0.12,32),(.38,15),(.59,-18),(.84,-30),(1.06,-24),(1.32,4),(1.52,27),(1.77,35)]]
for i in range(len(nodes)-1):
    x,y,_ = nodes[i]; xx,yy,_ = nodes[i+1]
    surface += f'<path d="M{x:.2f},{y:.2f} L{xx:.2f},{yy:.2f}" stroke="#bba9d5" stroke-width="1.25" stroke-opacity=".65"/>'
for i,(x,y,z) in enumerate(nodes):
    color = '#d9a586' if i%3==0 else '#a896cb' if i%3==1 else '#83b8b4'
    surface += f'<circle cx="{x:.2f}" cy="{y:.2f}" r="7" fill="{color}" fill-opacity=".10"/>'
    surface += f'<circle class="node node-{i%3}" cx="{x:.2f}" cy="{y:.2f}" r="3.4" fill="{color}" stroke="#fff" stroke-width="1.4"/>'

svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="300" viewBox="0 0 1200 300" role="img" aria-labelledby="title desc">
<title id="title">Yuezhe Yang · Biomedical AI</title>
<desc id="desc">An original code-drawn continuous manifold connects molecular structures and learned representations. Biomedical AI, multimodal learning, and 3D imaging.</desc>
<defs>
  <linearGradient id="paper" x2="1" y2=".45"><stop stop-color="#fafaff"/><stop offset="1" stop-color="#fffdfa"/></linearGradient>
  <linearGradient id="mesh" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#71aaa8"/><stop offset=".6" stop-color="#9d8bc0"/><stop offset="1" stop-color="#d4a78d"/></linearGradient>
  <radialGradient id="wash"><stop stop-color="#ece8fa" stop-opacity=".85"/><stop offset="1" stop-color="#f7f5fc" stop-opacity="0"/></radialGradient>
  <clipPath id="frame"><rect x="1" y="1" width="1198" height="298" rx="24"/></clipPath>
</defs>
<style>
 .manifold{{animation:float 7s ease-in-out infinite;transform-origin:973px 151px}}
 .node{{animation:breathe 5s ease-in-out infinite}} .node-1{{animation-delay:-1.6s}} .node-2{{animation-delay:-3.2s}}
 @keyframes float{{0%,100%{{transform:translateY(0)}}50%{{transform:translateY(-4px)}}}}
 @keyframes breathe{{0%,100%{{opacity:.72}}50%{{opacity:1}}}}
 @media(prefers-reduced-motion:reduce){{.manifold,.node{{animation:none}}}}
</style>
<g clip-path="url(#frame)">
 <rect width="1200" height="300" fill="url(#paper)"/>
 <ellipse cx="982" cy="150" rx="216" ry="156" fill="url(#wash)"/>
 <g font-family="Arial,Helvetica,sans-serif">
  <text x="56" y="51" font-size="17" font-weight="600" fill="#7d6b9b">HELLO, I'M</text>
  <text x="51" y="132" font-size="69" font-weight="700" letter-spacing="-2" fill="#34314f">Yuezhe Yang</text>
  <text x="56" y="182" font-size="24" fill="#b46a4e">aka YoungBean</text>
  <text x="56" y="240" font-size="21" fill="#5c607b">Biomedical AI · Multimodal learning · 3D imaging</text>
 </g>
 <g class="manifold">{surface}</g>
</g>
<rect x="1" y="1" width="1198" height="298" rx="24" fill="none" stroke="#e7e3f1" stroke-width="1.5"/>
</svg>'''
OUT.write_text(svg)
print(f'Generated {OUT.name}: {len(svg.encode()):,} bytes, pure SVG with no embedded images.')
