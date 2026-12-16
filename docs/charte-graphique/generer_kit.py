"""Kit graphique de la charte Echoes of Love : éléments sans fond (PNG transparents et SVG)."""
import os, sys, math, random, shutil, json
from PIL import Image, ImageDraw, ImageFilter, ImageFont

REPO = sys.argv[1]; OUT = sys.argv[2]
PS = "/private/tmp/claude-501/s/764645155808/scratchpad/"
WEB = REPO + "/assets3d/web/"
shutil.rmtree(OUT, ignore_errors=True)
D = {k: os.path.join(OUT, k) for k in ("01-logos", "02-horloge", "03-signes", "04-textures", "05-couleurs", "06-polices", "07-maquettes-3d", "08-personnages")}
for d in D.values(): os.makedirs(d)

NUIT = (7, 11, 20); ENCRE = (9, 13, 24); IVOIRE = (239, 233, 220); BRAISE = (224, 102, 46); BRAISE2 = (255, 180, 106); SPECTRE = (134, 168, 255)
def hx(c): return "#%02x%02x%02x" % c[:3]
SERIF = PS + "police_shippori/ShipporiMincho-Regular.ttf"; SERIF6 = PS + "police_shippori/ShipporiMincho-SemiBold.ttf"
SANS = os.path.expanduser("~/Library/Fonts/Montserrat-VariableFont_wght.ttf")
def sans(px, wt=600):
    f = ImageFont.truetype(SANS, int(px))
    try: f.set_variation_by_axes([wt])
    except Exception: pass
    return f
def svg(path, w, h, body):
    open(path, "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">\n{body}\n</svg>\n')

# ---------- 01 logos (fichiers de l'équipe, convertis en PNG sans perte)
for src, dst in (("logo-echoes-of-love.webp", "logo-complet"), ("logo-compact.webp", "logo-compact"), ("logo-mot.webp", "logo-mot-echoes"), ("sceau.webp", "sceau")):
    Image.open(WEB + "interface/" + src).convert("RGBA").save(f"{D['01-logos']}/{dst}.png", optimize=True)

# versions pour fond clair : ivoire -> nuit, écho en spectre profond, braise un peu plus sombre ; et monochrome nuit
import numpy as np
def clair(src, dst, halo=0.55):
    a = np.asarray(Image.open(src).convert("RGBA")).astype(np.float32)
    r, g, b, al = a[..., 0], a[..., 1], a[..., 2], a[..., 3]
    mx = a[..., :3].max(-1); mn = a[..., :3].min(-1); ch = mx - mn; lum = (0.299 * r + 0.587 * g + 0.114 * b) / 255
    bleu = (b > r + 8)
    braise = (~bleu) & (ch > 60) & (r > b)
    ivoire = ~(bleu | braise)
    out = np.zeros_like(a)
    # ivoire -> nuit : plus le pixel est clair, plus il devient sombre (garde le grain usé des lettres)
    t = np.clip(1 - lum, 0, 1)[..., None]
    nuit = np.array([7, 11, 20], np.float32); gris = np.array([70, 76, 92], np.float32)
    out[..., :3] = np.where(ivoire[..., None], nuit + t * (gris - nuit), 0)
    out[..., 3] = np.where(ivoire, al, 0)
    # les braises pâles et les poussières translucides deviennent gris clair, pas des points noirs
    k = np.clip((150 - al) / 150, 0, 1)[..., None]
    out[..., :3] = np.where(ivoire[..., None], out[..., :3] * (1 - k) + np.array([150, 150, 156], np.float32) * k, out[..., :3])
    # écho bleu -> spectre profond, plus discret
    out[..., :3] = np.where(bleu[..., None], np.array([46, 72, 158], np.float32), out[..., :3])
    out[..., 3] = np.where(bleu, al * halo, out[..., 3])
    # braise -> même teinte, 12 % plus sombre pour tenir sur l'ivoire
    out[..., :3] = np.where(braise[..., None], a[..., :3] * 0.86, out[..., :3])
    out[..., 3] = np.where(braise, al, out[..., 3])
    Image.fromarray(np.clip(out, 0, 255).astype(np.uint8), "RGBA").save(dst, optimize=True)
def mono(src, dst):
    a = np.asarray(Image.open(src).convert("RGBA")).astype(np.float32)
    bleu = a[..., 2] > a[..., 0] + 8
    out = np.zeros_like(a); out[..., :3] = np.array([7, 11, 20], np.float32)
    al = np.where(bleu, 0, a[..., 3]); al = np.where(al < 60, 0, al)
    # retire les braises isolées (petites taches), garde les lettres, l'horloge, les filets et la ligne de titre
    from scipy import ndimage
    lab, n = ndimage.label(al > 0)
    taille = ndimage.sum(np.ones_like(al), lab, range(1, n + 1))
    seuil = (a.shape[0] * a.shape[1]) * 0.00006
    garde = np.ones(n + 1, bool); garde[0] = False
    for i, sl in enumerate(ndimage.find_objects(lab), start=1):
        h, w = sl[0].stop - sl[0].start, sl[1].stop - sl[1].start
        rond = max(h, w) / max(1, min(h, w)) < 1.8 and taille[i - 1] / (h * w) > 0.55
        if taille[i - 1] < seuil and rond: garde[i] = False
    al = np.clip(al * 1.35, 0, 255)
    out[..., 3] = np.where(garde[lab], al, 0)
    Image.fromarray(out.astype(np.uint8), "RGBA").save(dst, optimize=True)
for n in ("logo-complet", "logo-compact", "logo-mot-echoes", "sceau"):
    clair(f"{D['01-logos']}/{n}.png", f"{D['01-logos']}/{n}-fond-clair.png")
    mono(f"{D['01-logos']}/{n}.png", f"{D['01-logos']}/{n}-monochrome-nuit.png")

# ---------- 02 horloge : le O du logo (même géométrie que l'interface du jeu)
def horloge_svg(heure=16.0, part=None, fond=True, ivoire=IVOIRE):
    g = []
    for i in range(12):
        a = math.radians(i * 30); r1 = 42 - 3 - (9 if i % 3 == 0 else 5); r2 = 42 - 5
        g.append(f'<line x1="{60 + r1 * math.sin(a):.2f}" y1="{60 - r1 * math.cos(a):.2f}" x2="{60 + r2 * math.sin(a):.2f}" y2="{60 - r2 * math.cos(a):.2f}" stroke="{hx(ivoire)}" stroke-width="2" stroke-linecap="round"/>')
    am = math.radians((heure % 1) * 360); ah = math.radians((heure % 12) * 30)
    arc = ""
    if part is not None:
        arc = f'<circle cx="60" cy="60" r="54" fill="none" stroke="{hx(ivoire)}" stroke-opacity=".16" stroke-width="2"/>'
        if part > 0:
            e = math.radians(360 * min(part, 0.9999)); large = 1 if part > 0.5 else 0
            arc += f'<path d="M60 6 A54 54 0 {large} 1 {60 + 54 * math.sin(e):.2f} {60 - 54 * math.cos(e):.2f}" fill="none" stroke="{hx(BRAISE)}" stroke-width="2.5"/>'
    return (arc + f'<circle cx="60" cy="60" r="42" fill="{hx(ENCRE) if fond else "none"}" fill-opacity="{.5 if fond else 0}" stroke="{hx(ivoire)}" stroke-width="6"/>' + "".join(g)
            + f'<line x1="60" y1="60" x2="{60 + 22 * math.sin(ah):.2f}" y2="{60 - 22 * math.cos(ah):.2f}" stroke="{hx(BRAISE)}" stroke-width="5" stroke-linecap="round"/>'
            + f'<line x1="60" y1="60" x2="{60 + 33 * math.sin(am):.2f}" y2="{60 - 33 * math.cos(am):.2f}" stroke="{hx(ivoire)}" stroke-width="2.5" stroke-linecap="round"/>'
            + f'<circle cx="60" cy="60" r="4" fill="{hx(BRAISE)}"/>')
def horloge_png(path, px, heure=16.0, part=None, fond=True, ivoire=IVOIRE):
    K = 4; n = px * K; s = n / 120; im = Image.new("RGBA", (n, n), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    def P(x, y): return (x * s, y * s)
    if part is not None:
        d.ellipse((*P(6, 6), *P(114, 114)), outline=ivoire + (41,), width=int(2 * s))
        if part > 0: d.arc((*P(6, 6), *P(114, 114)), -90, -90 + 360 * part, fill=BRAISE + (255,), width=int(2.5 * s))
    d.ellipse((*P(18, 18), *P(102, 102)), fill=ENCRE + (128,) if fond else None, outline=ivoire + (255,), width=int(6 * s))
    for i in range(12):
        a = math.radians(i * 30); r1 = 42 - 3 - (9 if i % 3 == 0 else 5); r2 = 42 - 5
        d.line((*P(60 + r1 * math.sin(a), 60 - r1 * math.cos(a)), *P(60 + r2 * math.sin(a), 60 - r2 * math.cos(a))), fill=ivoire + (255,), width=int(2 * s))
    am = math.radians((heure % 1) * 360); ah = math.radians((heure % 12) * 30)
    d.line((*P(60, 60), *P(60 + 22 * math.sin(ah), 60 - 22 * math.cos(ah))), fill=BRAISE + (255,), width=int(5 * s))
    d.line((*P(60, 60), *P(60 + 33 * math.sin(am), 60 - 33 * math.cos(am))), fill=ivoire + (255,), width=int(2.5 * s))
    d.ellipse((*P(56, 56), *P(64, 64)), fill=BRAISE + (255,))
    im.resize((px, px), Image.LANCZOS).save(path, optimize=True)
H = D["02-horloge"]
for nom, kw in (("horloge-16h", dict(heure=16.0)), ("horloge-9h", dict(heure=9.0)), ("horloge-16h-sans-cadran", dict(heure=16.0, fond=False)),
                ("horloge-boucle-arc-quart", dict(heure=10.75, part=0.25)), ("horloge-boucle-arc-moitie", dict(heure=12.5, part=0.5)), ("horloge-boucle-arc-complet", dict(heure=16.0, part=1.0)),
                ("horloge-16h-nuit", dict(heure=16.0, fond=False, ivoire=NUIT))):
    svg(f"{H}/{nom}.svg", 120, 120, horloge_svg(**kw))
    horloge_png(f"{H}/{nom}-2048.png", 2048, **kw)
for px in (512, 256, 128, 64): horloge_png(f"{H}/horloge-16h-{px}.png", px, heure=16.0)

# ---------- 03 signes de l'interface
S = D["03-signes"]
def degrade_filet(w, h, col, a, bord=0.14):
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); px = im.load()
    for i in range(w):
        t = i / (w - 1); k = max(0, min(1, t / bord, (1 - t) / bord))
        for j in range(h): px[i, j] = col + (int(255 * a * k),)
    return im
# filets : trait fin qui s'efface vers les bords
for nom, col, a in (("filet-ivoire", IVOIRE, 0.30), ("filet-ivoire-plein", IVOIRE, 0.85), ("filet-braise", BRAISE, 1.0)):
    degrade_filet(3840, 4, col, a).save(f"{S}/{nom}-3840x4.png", optimize=True)
    svg(f"{S}/{nom}.svg", 1000, 2, f'<defs><linearGradient id="g"><stop offset="0" stop-color="{hx(col)}" stop-opacity="0"/><stop offset=".14" stop-color="{hx(col)}" stop-opacity="{a}"/><stop offset=".86" stop-color="{hx(col)}" stop-opacity="{a}"/><stop offset="1" stop-color="{hx(col)}" stop-opacity="0"/></linearGradient></defs><rect width="1000" height="2" fill="url(#g)"/>')
# filets encadrant un mot (le « OF LOVE » du logo)
def filets_mot(mot, path, px=96, col=BRAISE):
    f = sans(px, 600); tr = px * 0.42; d0 = ImageDraw.Draw(Image.new("RGBA", (8, 8)))
    tw = sum(d0.textlength(c, font=f) + tr for c in mot) - tr; L = px * 3.6; gap = px * 0.75
    W = int(2 * L + 2 * gap + tw + 40); Hh = int(px * 1.6); im = Image.new("RGBA", (W, Hh), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    y = Hh / 2; d.rectangle((20, y - px * 0.02, 20 + L, y + px * 0.02), fill=IVOIRE + (77,)); d.rectangle((W - 20 - L, y - px * 0.02, W - 20, y + px * 0.02), fill=IVOIRE + (77,))
    x = 20 + L + gap
    for c in mot: d.text((x, y), c, font=f, fill=col + (255,), anchor="lm"); x += d.textlength(c, font=f) + tr
    im.save(path, optimize=True)
filets_mot("OF LOVE", f"{S}/filets-of-love.png"); filets_mot("PROLOGUE", f"{S}/filets-prologue.png"); filets_mot("STORYBOARD", f"{S}/filets-storyboard.png")
svg(f"{S}/filets-modele.svg", 1000, 80, f'<rect x="0" y="39.5" width="330" height="1" fill="{hx(IVOIRE)}" fill-opacity=".3"/><rect x="670" y="39.5" width="330" height="1" fill="{hx(IVOIRE)}" fill-opacity=".3"/>'
    f'<text x="500" y="40" text-anchor="middle" dominant-baseline="middle" font-family="Montserrat" font-weight="600" font-size="22" letter-spacing="9.2" fill="{hx(BRAISE)}">OF LOVE</text>')
# l'écho : le mot doublé d'un fantôme bleu, halo ivoire
def echo(mot, path, px=280, wt=400):
    f = ImageFont.truetype(SERIF if wt < 600 else SERIF6, px); d0 = ImageDraw.Draw(Image.new("RGBA", (8, 8))); tw = d0.textlength(mot, font=f)
    W = int(tw + px * 1.2); Hh = int(px * 1.75); x0 = px * 0.6; y0 = px * 0.2
    halo = Image.new("RGBA", (W, Hh), (0, 0, 0, 0)); ImageDraw.Draw(halo).text((x0, y0), mot, font=f, fill=IVOIRE + (72,)); halo = halo.filter(ImageFilter.GaussianBlur(px * 0.08))
    im = Image.new("RGBA", (W, Hh), (0, 0, 0, 0)); im.alpha_composite(halo); d = ImageDraw.Draw(im)
    lay = Image.new("RGBA", (W, Hh), (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
    dl.text((x0 - px * 0.075, y0), mot, font=f, fill=SPECTRE + (31,)); dl.text((x0 - px * 0.035, y0), mot, font=f, fill=SPECTRE + (66,))
    im.alpha_composite(lay); ImageDraw.Draw(im).text((x0, y0), mot, font=f, fill=IVOIRE + (255,))
    im.crop(im.getbbox()).save(path, optimize=True)
echo("Echoes", f"{S}/echo-echoes.png"); echo("Écho", f"{S}/echo-mot.png"); echo("Douze plans", f"{S}/echo-titre-exemple.png", 200)
svg(f"{S}/echo-modele.svg", 900, 220, "".join(f'<text x="{60 - dx}" y="150" font-family="Shippori Mincho" font-size="130" fill="{c}" fill-opacity="{o}">Écho</text>' for dx, c, o in ((10, hx(SPECTRE), .12), (5, hx(SPECTRE), .26), (0, hx(IVOIRE), 1))))
# verre fumé : panneau translucide à poser sur une image (le flou d'arrière-plan se règle dans l'outil)
def verre(w, h, path):
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); px = im.load()
    for j in range(h):
        a = int(255 * (0.62 - 0.16 * j / (h - 1)))
        for i in range(w): px[i, j] = ENCRE + (a,)
    f = degrade_filet(w, max(2, h // 400), IVOIRE, 0.30); im.alpha_composite(f, (0, 0)); im.alpha_composite(f, (0, h - f.height))
    im.save(path, optimize=True)
verre(1600, 900, f"{S}/verre-fume-1600x900.png"); verre(1200, 1600, f"{S}/verre-fume-1200x1600.png"); verre(3200, 400, f"{S}/verre-fume-bandeau-3200x400.png")
svg(f"{S}/verre-fume.svg", 800, 450, f'<defs><linearGradient id="t" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{hx(ENCRE)}" stop-opacity=".62"/><stop offset="1" stop-color="{hx(ENCRE)}" stop-opacity=".46"/></linearGradient>'
    f'<linearGradient id="f"><stop offset="0" stop-color="{hx(IVOIRE)}" stop-opacity="0"/><stop offset=".14" stop-color="{hx(IVOIRE)}" stop-opacity=".3"/><stop offset=".86" stop-color="{hx(IVOIRE)}" stop-opacity=".3"/><stop offset="1" stop-color="{hx(IVOIRE)}" stop-opacity="0"/></linearGradient></defs>'
    '<rect width="800" height="450" rx="2" fill="url(#t)"/><rect width="800" height="1" fill="url(#f)"/><rect y="449" width="800" height="1" fill="url(#f)"/>')
# touches du clavier (kbd)
for t in ("E", "C", "R", "Tab", "Échap", "ZQSD", "Espace"):
    for br in (False, True):
        hgt = 176; f = sans(hgt * 0.46, 600); d0 = ImageDraw.Draw(Image.new("RGBA", (8, 8))); tw = d0.textlength(t, font=f); w = int(max(hgt, tw + hgt * 0.56))
        im = Image.new("RGBA", (w + 8, hgt + 8), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        d.rectangle((4, 4, 4 + w, 4 + hgt), fill=IVOIRE + (18,), outline=(BRAISE if br else IVOIRE) + (255 if br else 77,), width=6)
        d.text((4 + w / 2, 4 + hgt / 2), t, font=f, fill=(BRAISE2 if br else IVOIRE) + (255,), anchor="mm")
        nom = t.lower().replace("é", "e")
        im.save(f"{S}/touche-{nom}{'-active' if br else ''}.png", optimize=True)
svg(f"{S}/touche-modele.svg", 60, 60, f'<rect x="1" y="1" width="58" height="58" rx="1" fill="{hx(IVOIRE)}" fill-opacity=".07" stroke="{hx(IVOIRE)}" stroke-opacity=".3" stroke-width="2"/><text x="30" y="31" text-anchor="middle" dominant-baseline="middle" font-family="Montserrat" font-weight="600" font-size="27" fill="{hx(IVOIRE)}">E</text>')
# repères de cadre, flèche, pastille de plan, frise de la boucle
svg(f"{S}/reperes-de-cadre.svg", 400, 240, f'<path d="M2 34V2H34" fill="none" stroke="{hx(BRAISE)}" stroke-width="3"/><path d="M366 238H398V206" fill="none" stroke="{hx(BRAISE)}" stroke-width="3"/>')
im = Image.new("RGBA", (1600, 960), (0, 0, 0, 0)); d = ImageDraw.Draw(im); d.line((6, 130, 6, 6, 130, 6), fill=BRAISE + (255,), width=12); d.line((1470, 954, 1594, 954, 1594, 830), fill=BRAISE + (255,), width=12); im.save(f"{S}/reperes-de-cadre-1600x960.png", optimize=True)
svg(f"{S}/fleche.svg", 26, 40, f'<path d="M0 0L26 20L0 40Z" fill="{hx(BRAISE)}"/>')
im = Image.new("RGBA", (260, 400), (0, 0, 0, 0)); ImageDraw.Draw(im).polygon([(0, 0), (260, 200), (0, 400)], fill=BRAISE + (255,)); im.save(f"{S}/fleche-260x400.png", optimize=True)
svg(f"{S}/pastille-plan.svg", 140, 40, f'<rect width="140" height="40" fill="{hx(BRAISE)}"/><text x="70" y="21" text-anchor="middle" dominant-baseline="middle" font-family="Montserrat" font-weight="600" font-size="15" letter-spacing="4.5" fill="{hx(NUIT)}">PLAN 01</text>')
for k in range(1, 13):
    f = sans(62, 600); im = Image.new("RGBA", (560, 160), BRAISE + (255,)); d = ImageDraw.Draw(im); x = 280 - (sum(d.textlength(c, font=f) + 19 for c in f"PLAN {k:02d}") - 19) / 2
    for c in f"PLAN {k:02d}": d.text((x, 80), c, font=f, fill=NUIT + (255,), anchor="lm"); x += d.textlength(c, font=f) + 19
    im.save(f"{S}/pastille-plan-{k:02d}.png", optimize=True)
tk = "".join(f'<rect x="{80 + h_ * 120 - 0.5}" y="22" width="1" height="16" fill="{hx(IVOIRE)}" fill-opacity=".74"/><text x="{80 + h_ * 120}" y="62" text-anchor="middle" font-family="Shippori Mincho" font-size="17" fill="{hx(IVOIRE)}">{9 + h_} h</text>' for h_ in range(8))
svg(f"{S}/frise-boucle-9h-16h.svg", 1000, 80, f'<rect x="80" y="29.5" width="840" height="1" fill="{hx(IVOIRE)}" fill-opacity=".46"/><rect x="200" y="26" width="240" height="8" fill="{hx(BRAISE)}"/>{tk}')

# ---------- 04 textures et lumières (calques à poser par-dessus une image)
T = D["04-textures"]; W4, H4 = 3840, 2160
random.seed(7); im = Image.new("RGBA", (W4, H4), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
for _ in range(1400):
    x = random.random() * W4; y = H4 - (random.random() ** 2.2) * H4; r = random.choice((2, 2, 3, 4, 5, 6))
    d.ellipse((x - r, y - r, x + r, y + r), fill=(240, 150, 90, int(50 + 190 * random.random() * (y / H4))))
glow = im.filter(ImageFilter.GaussianBlur(6)); glow.alpha_composite(im); glow.save(f"{T}/braises-qui-montent-3840x2160.png", optimize=True)
def halo(col, force, path):
    m = Image.new("L", (W4 // 4, H4 // 4), 0); ImageDraw.Draw(m).ellipse((W4 // 16, H4 // 16, W4 * 3 // 16, H4 * 3 // 16), fill=255); m = m.filter(ImageFilter.GaussianBlur(90)).resize((W4, H4), Image.BILINEAR)
    im = Image.new("RGBA", (W4, H4), col + (0,)); im.putalpha(m.point(lambda v: int(v * force))); im.save(path, optimize=True)
halo(BRAISE, 0.55, f"{T}/halo-braise-3840x2160.png"); halo(SPECTRE, 0.40, f"{T}/halo-spectre-3840x2160.png")
m = Image.new("L", (W4 // 8, H4 // 8), 0); px = m.load()
for j in range(m.height):
    for i in range(m.width):
        r = math.hypot((i / m.width - 0.5) / 0.5, (j / m.height - 0.46) / 0.5) / 1.25; px[i, j] = int(255 * 0.62 * min(1, max(0, (r - 0.52) / 0.48)))
v = Image.new("RGBA", (W4, H4), (4, 7, 14, 0)); v.putalpha(m.resize((W4, H4), Image.BILINEAR)); v.save(f"{T}/vignette-nuit-3840x2160.png", optimize=True)

# ---------- 05 couleurs
C = D["05-couleurs"]
PAL = [("Nuit", NUIT, "fond, texte sur braise"), ("Encre", ENCRE, "teinte des panneaux de verre (62 % en haut, 46 % en bas)"), ("Ivoire", IVOIRE, "titres, texte principal ; 74 % texte courant, 46 % mentions, 30 % filets"),
       ("Braise", BRAISE, "la seule couleur d'accent : aiguille, arc, étiquettes, pastilles"), ("Braise claire", BRAISE2, "chiffres et heures en valeur, touche active"), ("Spectre", SPECTRE, "le monde fantôme et l'écho des titres (26 % puis 12 %)")]
open(f"{C}/couleurs.css", "w").write(":root {\n" + "".join(f"  --{n.lower().replace(' ', '-').replace('è', 'e')}: {hx(c)}; /* {u} */\n" for n, c, u in PAL) + "  --ivoire-74: rgba(239, 233, 220, .74);\n  --ivoire-46: rgba(239, 233, 220, .46);\n  --filet: rgba(239, 233, 220, .30);\n}\n")
json.dump([{"nom": n, "hex": hx(c), "rvb": list(c), "usage": u} for n, c, u in PAL], open(f"{C}/couleurs.json", "w"), ensure_ascii=False, indent=2)
open(f"{C}/couleurs.gpl", "w").write("GIMP Palette\nName: Echoes of Love\nColumns: 6\n#\n" + "".join(f"{c[0]:3d} {c[1]:3d} {c[2]:3d}\t{n}\n" for n, c, _ in PAL))
for n, c, _ in PAL: Image.new("RGB", (512, 512), c).save(f"{C}/pastille-{n.lower().replace(' ', '-').replace('è', 'e')}.png")
sw = "".join(f'<rect x="{i * 170}" y="0" width="150" height="150" fill="{hx(c)}"{" stroke=\"#efe9dc\" stroke-opacity=\".3\"" if c in (NUIT, ENCRE) else ""}/><text x="{i * 170}" y="180" font-family="Montserrat" font-weight="600" font-size="15" fill="{hx(IVOIRE)}">{n}</text><text x="{i * 170}" y="202" font-family="Montserrat" font-size="13" fill="{hx(IVOIRE)}" fill-opacity=".74">{hx(c).upper()}</text>' for i, (n, c, _) in enumerate(PAL))
svg(f"{C}/palette.svg", 1000, 210, sw)

# ---------- 06 polices (licence OFL : redistribution autorisée avec la licence)
F = D["06-polices"]
for f in ("ShipporiMincho-Regular.ttf", "ShipporiMincho-SemiBold.ttf", "ShipporiMincho-ExtraBold.ttf"): shutil.copy(PS + "police_shippori/" + f, F)
shutil.copy(SANS, F + "/Montserrat-VariableFont_wght.ttf")
for f in ("ShipporiMincho-Regular.woff", "ShipporiMincho-SemiBold.woff", "ShipporiMincho-ExtraBold.woff", "Montserrat.woff", "OFL-Montserrat.txt", "OFL-ShipporiMincho.txt"): shutil.copy(WEB + "polices/" + f, F)

# ---------- 07 maquettes 3D et 08 personnages (rendus Blender, fond transparent)
for f in sorted(os.listdir(PS + "r3d/v2")): shutil.copy(PS + "r3d/v2/" + f, D["07-maquettes-3d"] + "/" + f.replace("iso_", "maquette-").replace("_", "-"))
for src, dst in (("perso_eleve_garcon", "sam"), ("perso_eleve_fille", "ines"), ("perso_bibliothecaire", "mme-aubert"), ("perso_jeune_fille_fantome", "fantome")):
    shutil.copy(PS + "canva/" + src + ".png", f"{D['08-personnages']}/{dst}.png")
shutil.copy(WEB + "dessin_sam.png", D["08-personnages"] + "/dessin-de-sam-par-ines.png"); shutil.copy(WEB + "dessin_ines.png", D["08-personnages"] + "/dessin-d-ines-par-sam.png")
print("ok")
