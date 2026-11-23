"""Export a static vector version of the website's Waves shader (no dependencies).

Geometry translated from pascalamiet.github.io/waves.js, adapted from
React Bits Waves by David Haz. See ../licenses/react-bits-LICENSE.md.
Uses background.js settings and styles.css opacity; flow time is fixed at 0.
Run from any directory: python3 path/to/generate_title_background.py
"""
from pathlib import Path
import math

WIDTH, HEIGHT = 1280, 720
MASK = 0xFFFFFFFF
GRADIENTS = [(1,1),(-1,1),(1,-1),(-1,-1),(1,0),(-1,0),
             (1,0),(-1,0),(0,1),(0,-1),(0,1),(0,-1)]


def gradient(x, y):
    qx, qy = (x + 65536) & MASK, (y + 65536) & MASK
    qx, qy = (1103515245 * ((qx >> 1) ^ qy)) & MASK, (1103515245 * ((qy >> 1) ^ qx)) & MASK
    n = (1103515245 * (qx ^ (qy >> 3))) & MASK
    return GRADIENTS[(n >> 16) % 12]


def ease(t):
    return t*t*t*(t*(t*6-15)+10)


def perlin(x, y):
    ix, iy = math.floor(x), math.floor(y)
    fx, fy = x-ix, y-iy
    vals = []
    for dx, dy in [(0,0),(1,0),(0,1),(1,1)]:
        gx, gy = gradient(ix+dx, iy+dy)
        vals.append(gx*(fx-dx)+gy*(fy-dy))
    a = vals[0] + (vals[1]-vals[0])*ease(fx)
    b = vals[2] + (vals[3]-vals[2])*ease(fx)
    return a + (b-a)*ease(fy)


# Shared path geometry; the writer below applies each color palette.
commands = []
margin = 32*1.1 + 87.5 + 20 + 8
reach_v = HEIGHT/2+margin
half = math.ceil((WIDTH/2+margin)/10)
for line in range(-half,half+1):
    u = line*10
    for j in range(math.ceil(reach_v*2/4)+1):
        v = -reach_v+j*4
        turn = perlin(u*.002, v*.0015)*12
        x = WIDTH/2+u+math.cos(turn)*32
        y = HEIGHT-(HEIGHT/2+v+math.sin(turn)*16)
        commands.append(f'{x:.3f} {y:.3f} '+('m' if j == 0 else 'l'))
    commands.append('S')
def write_background():
    filename = 'title-waves.pdf'
    background = (1,1,1)
    accent = (0,83/255,214/255)
    # Website line alpha = shader base (0.62) * container opacity (0.12).
    alpha = .62*.12
    rgb = [(1-alpha)*b+alpha*c for b,c in zip(background,accent)]
    fill = ' '.join(f'{c:.6f}' for c in background)
    stroke = ' '.join(f'{c:.6f}' for c in rgb)
    painting = [fill+' rg 0 0 1280 720 re f', stroke+' RG', '1 w 1 J 1 j']
    stream = ('\n'.join(painting+commands)+'\n').encode('ascii')
    objects = [b'<< /Type /Catalog /Pages 2 0 R >>',
               b'<< /Type /Pages /Kids [3 0 R] /Count 1 >>',
               b'<< /Type /Page /Parent 2 0 R /MediaBox [0 0 1280 720] /Resources << >> /Contents 4 0 R >>',
               f'<< /Length {len(stream)} >>\nstream\n'.encode()+stream+b'endstream']
    pdf = bytearray(b'%PDF-1.4\n')
    offsets = [0]
    for i, obj in enumerate(objects,1):
        offsets.append(len(pdf))
        pdf.extend(f'{i} 0 obj\n'.encode()+obj+b'\nendobj\n')
    xref = len(pdf)
    pdf.extend(f'xref\n0 {len(objects)+1}\n0000000000 65535 f \n'.encode())
    for offset in offsets[1:]:
        pdf.extend(f'{offset:010d} 00000 n \n'.encode())
    pdf.extend(f'trailer\n<< /Size {len(objects)+1} /Root 1 0 R >>\nstartxref\n{xref}\n%%EOF\n'.encode())
    out = Path(__file__).resolve().parent.parent/'figures'/filename
    if not out.exists() or out.read_bytes() != pdf:
        out.write_bytes(pdf)
    print(out)


write_background()
