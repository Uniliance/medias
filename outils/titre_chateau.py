"""Titre « CHÂTEAU INTÉRIEUR » au-dessus de la tête : voile turquoise léger en haut + lettres or espacées (Cinzel)."""
import numpy as np, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W, H = 1080, 1920
F = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'polices') + '/'
a = np.zeros((H, W, 4), dtype='uint8'); a[..., :3] = (4, 30, 40)
t = np.clip(1 - np.arange(H) / 640, 0, 1) ** 1.5          # voile : 0,70 en haut -> 0 vers y=560
a[..., 3] = (t * 205)[:, None].astype('uint8')
img = Image.fromarray(a, 'RGBA')
def lettres(d, txt, f, y, fill, sp):
    w = sum(f.getlength(c) for c in txt) + sp * (len(txt) - 1); x = (W - w) / 2
    for c in txt: d.text((x, y), c, font=f, fill=fill); x += f.getlength(c) + sp
    return w
txt = "CHÂTEAU INTÉRIEUR"; f = ImageFont.truetype(F + 'Cinzel400.ttf', 62)
ombre = Image.new('RGBA', (W, H), (0, 0, 0, 0)); lettres(ImageDraw.Draw(ombre), txt, f, 156, (0, 12, 18, 170), 12)
img = Image.alpha_composite(img, ombre.filter(ImageFilter.GaussianBlur(7)))
d = ImageDraw.Draw(img)
w = lettres(d, txt, f, 150, (240, 222, 170, 255), 12)
d.line((W/2 - 120, 246, W/2 - 18, 246), fill=(200, 168, 110, 235), width=2)
d.line((W/2 + 18, 246, W/2 + 120, 246), fill=(200, 168, 110, 235), width=2)
d.polygon([(W/2, 237), (W/2 + 9, 246), (W/2, 255), (W/2 - 9, 246)], fill=(190, 36, 92, 255))
img.save('titre.png')
