"""Écran de fin « appli » 1080x1920 : nuit turquoise pétrole, or, touche framboise (univers de l'appli et de /appli)."""
import os, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W, H = 1080, 1920
F = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'polices') + '/'
def font(n, s): return ImageFont.truetype(F + n, s)
OR, OR_CLAIR, CREME, FRAMBOISE = (200,168,110), (233,211,160), (248,240,224), (190,36,92)

# fond : haut #051a22 -> bas #0d3d4a, retourné un peu pour que le bas reste turquoise (jamais noir)
y = np.linspace(0, 1, H)[:, None, None]
haut, bas = np.array([4,30,40]), np.array([9,74,88])
bg = (haut + (bas - haut) * (y ** 0.9)) * np.ones((H, W, 3))
img = Image.fromarray(bg.astype('uint8'))
# halo doré en haut, halo framboise très discret en bas
def halo(cx, cy, rx, ry, col, a):
    m = Image.new('L', (W, H), 0); ImageDraw.Draw(m).ellipse((cx-rx, cy-ry, cx+rx, cy+ry), fill=a)
    return Image.composite(Image.new('RGB', (W, H), col), img, m.filter(ImageFilter.GaussianBlur(140)))
img = halo(540, 380, 520, 420, (200,168,110), 26)
img = halo(540, 1800, 520, 260, FRAMBOISE, 26)
# grain léger
rng = np.random.default_rng(3)
g = rng.normal(0, 3.2, (H, W, 1))
img = Image.fromarray(np.clip(np.asarray(img).astype('float') + g, 0, 255).astype('uint8'))
d = ImageDraw.Draw(img)

def centre(t, f, y, fill, sp=0):
    if sp:
        w = sum(f.getlength(c) for c in t) + sp * (len(t) - 1); x = (W - w) / 2
        for c in t: d.text((x, y), c, font=f, fill=fill); x += f.getlength(c) + sp
    else: d.text(((W - f.getlength(t)) / 2, y), t, font=f, fill=fill)

# logo
logo = Image.open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'modeles', 'logo-chateau.png')).convert('RGBA'); S = 460
logo = logo.resize((S, S), Image.LANCZOS)
m = Image.new('L', (S, S), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, S-1, S-1), 105, fill=255)
logo.putalpha(m)
sh = Image.new('L', (W, H), 0); ImageDraw.Draw(sh).rounded_rectangle((310, 400, 770, 872), 105, fill=130)
img = Image.composite(Image.new('RGB', (W, H), (2, 10, 14)), img, sh.filter(ImageFilter.GaussianBlur(26)))
img.paste(logo, ((W - S)//2, 380), logo); d = ImageDraw.Draw(img)

centre("L'APPLI DU CHÂTEAU INTÉRIEUR", font('Cinzel600.ttf', 40), 930, OR, 6)
centre("Ton monde intérieur", font('PlayfairI400.ttf', 84), 1020, CREME)
centre("a enfin une carte", font('PlayfairI400.ttf', 84), 1122, OR_CLAIR)
# filet doré avec un losange framboise au centre
d.line((380, 1290, 510, 1290), fill=OR, width=2); d.line((570, 1290, 700, 1290), fill=OR, width=2)
d.polygon([(540, 1274), (554, 1290), (540, 1306), (526, 1290)], fill=FRAMBOISE)
# bouton or
bw, bh, by = 700, 118, 1380
bt = Image.new('RGB', (bw, bh)); px = np.linspace(0, 1, bw)[None, :, None]
a, b = np.array([243,226,184]), np.array(OR)
bt = Image.fromarray((a + (b - a) * px * np.ones((bh, bw, 3))).astype('uint8'))
mk = Image.new('L', (bw, bh), 0); ImageDraw.Draw(mk).rounded_rectangle((0, 0, bw-1, bh-1), bh//2, fill=255)
glow = Image.new('L', (W, H), 0); ImageDraw.Draw(glow).rounded_rectangle(((W-bw)//2, by, (W+bw)//2, by+bh), bh//2, fill=110)
img = Image.composite(Image.new('RGB', (W, H), OR), img, glow.filter(ImageFilter.GaussianBlur(28)))
img.paste(bt, ((W - bw)//2, by), mk); d = ImageDraw.Draw(img)
ft = font('Cinzel600.ttf', 44); t = "uniliance.life/appli".upper()
w = sum(ft.getlength(c) for c in t) + 3 * (len(t) - 1); x = (W - w) / 2
for c in t: d.text((x, by + 33), c, font=ft, fill=(5, 26, 34)); x += ft.getlength(c) + 3
centre("Le lien est dans la bio", font('PlayfairI400.ttf', 44), 1560, CREME)
img.save('modeles/fin-appli.png')
