"""Planche de direction artistique v1 — « Sam & Inès et la Boucle Temporelle ».

Parti pris : une seule plaque, deux tirages. Le même couloir est « imprimé » deux fois :
1891 en gravure froide (hachures, une seule couleur vive : la flamme),
aujourd'hui en sérigraphie chaude (aplats, lumière de fenêtre).
Tout est dessiné ici, rien n'est repris des images du moodboard.
"""
import math
from pathlib import Path
import build_assets as BA

HERE = Path(__file__).parent
F, H = BA.F, BA.H
LIEN = {"lien": "#8e6bd6", "halo": "#c9b3ff", "nuit": "#2a1f4d"}
PAPIER = "#efe8da"

VPX, VPY, SW, SH = 550, 300, 1100, 620
S_FAR = 120 / 550


def P(side, s, v):
    """Point d'un mur latéral : s = 1/profondeur, v = 0 plafond, 1 sol."""
    x = VPX - 550 * s if side == "L" else VPX + 550 * s
    y = VPY + (-300 + 620 * v) * s
    return x, y


def poly(pts, **kw):
    a = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    attrs = " ".join(f'{k.replace("_", "-")}="{v}"' for k, v in kw.items())
    return f'<polygon points="{a}" {attrs}/>'


def wall_quad(side, d0, d1, v0, v1, **kw):
    return poly([P(side, 1 / d0, v0), P(side, 1 / d1, v0), P(side, 1 / d1, v1), P(side, 1 / d0, v1)], **kw)


def ogive(side, d0, d1, v_spring, v_bot, rise, **kw):
    pts = [P(side, 1 / d0, v_bot), P(side, 1 / d0, v_spring)]
    for i in range(1, 12):
        u = i / 12
        d = d0 + (d1 - d0) * u
        v = v_spring - rise * (math.sin(math.pi * u) ** 0.6)
        pts.append(P(side, 1 / d, v))
    pts += [P(side, 1 / d1, v_spring), P(side, 1 / d1, v_bot)]
    return poly(pts, **kw)


def figure(cx, base, Hh, who, world="humain", sil=None):
    """Personnage : sam, ines, adele. sil = couleur unique (silhouette)."""
    u = Hh
    ink = H["encre"] if world == "humain" else F["encre"]
    if who == "adele":
        col = LIEN["halo"] if world == "humain" else F["os"]
        op = 0.55 if world == "humain" else 0.82
        st = LIEN["lien"] if world == "humain" else F["givre"]
        g = [f'<g opacity="{op}">',
             f'<ellipse cx="{cx}" cy="{base-0.5*u}" rx="{0.24*u}" ry="{0.56*u}" fill="{col}" opacity="0.22"/>',
             # robe longue qui s'efface vers le bas
             f'<path d="M{cx-0.11*u} {base-0.74*u} L{cx+0.11*u} {base-0.74*u} L{cx+0.2*u} {base-0.04*u} '
             f'Q{cx+0.1*u} {base+0.02*u} {cx} {base-0.03*u} Q{cx-0.1*u} {base+0.02*u} {cx-0.2*u} {base-0.04*u} Z" '
             f'fill="{col}" stroke="{st}" stroke-width="{max(1.2, 0.012*u)}" stroke-linejoin="round"/>',
             f'<path d="M{cx-0.11*u} {base-0.72*u} L{cx-0.19*u} {base-0.42*u} M{cx+0.11*u} {base-0.72*u} L{cx+0.19*u} {base-0.42*u}" '
             f'stroke="{st}" stroke-width="{0.05*u}" stroke-linecap="round" fill="none"/>',
             f'<circle cx="{cx}" cy="{base-0.86*u}" r="{0.085*u}" fill="{col}" stroke="{st}" stroke-width="{max(1.2, 0.012*u)}"/>',
             # chignon
             f'<circle cx="{cx}" cy="{base-0.965*u}" r="{0.045*u}" fill="{st}"/>',
             f'<path d="M{cx-0.078*u} {base-0.895*u} Q{cx} {base-0.99*u} {cx+0.078*u} {base-0.895*u} Z" fill="{st}"/>',
             '</g>']
        return "\n".join(g)
    bas = H["sapin"] if who == "sam" else H["moutarde"]
    pull, peau, chev = H["pull"], "#e2b48f" if who == "sam" else "#c98f6b", "#3b2a1e" if who == "sam" else "#1d1613"
    if sil:
        bas = pull = peau = chev = sil
        ink = sil
    w = max(1.2, 0.014 * u)
    g = []
    lean = -0.015 * u if who == "sam" else 0.015 * u
    # jambes
    for dx in (-0.055, 0.055):
        g.append(f'<path d="M{cx+dx*u-0.045*u} {base-0.46*u} L{cx+dx*u+0.045*u} {base-0.46*u} L{cx+dx*u+0.04*u} {base-0.03*u} L{cx+dx*u-0.04*u} {base-0.03*u} Z" fill="{bas}" stroke="{ink}" stroke-width="{w}" stroke-linejoin="round"/>')
        g.append(f'<rect x="{cx+dx*u-0.05*u}" y="{base-0.035*u}" width="{0.11*u}" height="{0.035*u}" rx="{0.012*u}" fill="{ink}"/>')
    # bras
    for sx in (-1, 1):
        g.append(f'<path d="M{cx+sx*0.12*u} {base-0.75*u} L{cx+sx*0.17*u} {base-0.44*u}" stroke="{ink}" stroke-width="{0.075*u}" stroke-linecap="round"/>')
        g.append(f'<path d="M{cx+sx*0.12*u} {base-0.75*u} L{cx+sx*0.17*u} {base-0.44*u}" stroke="{pull}" stroke-width="{0.055*u}" stroke-linecap="round"/>')
    # buste
    g.append(f'<path d="M{cx-0.13*u} {base-0.78*u} L{cx+0.13*u} {base-0.78*u} L{cx+0.115*u} {base-0.44*u} L{cx-0.115*u} {base-0.44*u} Z" fill="{pull}" stroke="{ink}" stroke-width="{w}" stroke-linejoin="round"/>')
    if not sil:
        g.append(f'<rect x="{cx-0.115*u}" y="{base-0.47*u}" width="{0.23*u}" height="{0.03*u}" fill="{bas}"/>')
        g.append(f'<path d="M{cx-0.05*u} {base-0.78*u} L{cx} {base-0.70*u} L{cx+0.05*u} {base-0.78*u}" fill="{H["creme"]}" stroke="{ink}" stroke-width="{w*0.7}"/>')
        g.append(f'<circle cx="{cx}" cy="{base-0.715*u}" r="{0.016*u}" fill="{bas}"/>')
    # tête
    g.append(f'<circle cx="{cx+lean}" cy="{base-0.87*u}" r="{0.085*u}" fill="{peau}" stroke="{ink}" stroke-width="{w}"/>')
    if who == "sam":
        g.append(f'<path d="M{cx+lean-0.09*u} {base-0.88*u} Q{cx+lean-0.08*u} {base-0.99*u} {cx+lean+0.01*u} {base-0.975*u} Q{cx+lean+0.1*u} {base-0.97*u} {cx+lean+0.09*u} {base-0.89*u} Q{cx+lean+0.02*u} {base-0.93*u} {cx+lean-0.09*u} {base-0.88*u} Z" fill="{chev}"/>')
    else:
        g.append(f'<path d="M{cx+lean-0.1*u} {base-0.80*u} Q{cx+lean-0.12*u} {base-0.99*u} {cx+lean} {base-0.98*u} Q{cx+lean+0.12*u} {base-0.99*u} {cx+lean+0.1*u} {base-0.80*u} L{cx+lean+0.07*u} {base-0.80*u} Q{cx+lean+0.07*u} {base-0.92*u} {cx+lean} {base-0.925*u} Q{cx+lean-0.07*u} {base-0.92*u} {cx+lean-0.07*u} {base-0.80*u} Z" fill="{chev}"/>')
        if not sil:  # carnet
            g.append(f'<rect x="{cx+0.13*u}" y="{base-0.5*u}" width="{0.085*u}" height="{0.11*u}" rx="{0.01*u}" fill="{H["brique"]}" stroke="{ink}" stroke-width="{w*0.7}"/>')
    return "\n".join(g)


def scene(world):
    hum = world == "humain"
    if hum:
        ink, mur, mur2, plaf, sol, fond = H["encre"], "#ead7b0", "#d9bf8c", "#f3e7cf", "#c98f56", "#e2c896"
        ciel, rayon = "#fff1c4", H["lumiere"]
    else:
        ink, mur, mur2, plaf, sol, fond = F["encre"], "#44505f", "#37424f", "#2a323e", "#3a4552", "#303a47"
        ciel, rayon = "#8d9bab", F["givre"]
    g = [f'<rect width="{SW}" height="{SH}" fill="{mur}"/>']
    bl, br = (VPX - 120, VPY - 300 * S_FAR), (VPX + 120, VPY + 320 * S_FAR)
    # plans
    g.append(poly([(0, 0), (SW, 0), (br[0], bl[1]), (bl[0], bl[1])], fill=plaf))
    g.append(poly([(0, SH), (SW, SH), (br[0], br[1]), (bl[0], br[1])], fill=sol))
    g.append(poly([(0, 0), (bl[0], bl[1]), (bl[0], br[1]), (0, SH)], fill=mur))
    g.append(poly([(SW, 0), (br[0], bl[1]), (br[0], br[1]), (SW, SH)], fill=mur2))
    g.append(f'<rect x="{bl[0]}" y="{bl[1]:.1f}" width="240" height="{br[1]-bl[1]:.1f}" fill="{fond}"/>')
    # ombre hachurée mur droit + plafond
    g.append(poly([(SW, 0), (br[0], bl[1]), (br[0], br[1]), (SW, SH)], fill=f"url(#hach-{world})", opacity=0.55 if not hum else 0.22))
    g.append(poly([(0, 0), (SW, 0), (br[0], bl[1]), (bl[0], bl[1])], fill=f"url(#hach-{world})", opacity=0.5 if not hum else 0.12))
    # sol : fuyantes + traverses
    for i in range(-9, 10):
        x_near = VPX + i * 130
        g.append(f'<line x1="{x_near}" y1="{SH}" x2="{VPX + i*130*S_FAR:.1f}" y2="{br[1]:.1f}" stroke="{ink}" stroke-width="1.4" opacity="{0.28 if hum else 0.4}"/>')
    ds = [1.0, 1.35, 1.8, 2.35, 3.0, 3.75, 4.58]
    if not hum:  # damier de pierre
        for j in range(len(ds) - 1):
            y0, y1 = VPY + 320 / ds[j], VPY + 320 / ds[j + 1]
            for i in range(-9, 9):
                if (i + j) % 2 == 0:
                    g.append(poly([(VPX + i*130/ds[j], y0), (VPX + (i+1)*130/ds[j], y0),
                                   (VPX + (i+1)*130/ds[j+1], y1), (VPX + i*130/ds[j+1], y1)], fill=F["encre"], opacity=0.3))
    for d in ds[1:]:
        y = VPY + 320 / d
        g.append(f'<line x1="{VPX-550/d:.1f}" y1="{y:.1f}" x2="{VPX+550/d:.1f}" y2="{y:.1f}" stroke="{ink}" stroke-width="1.2" opacity="{0.2 if hum else 0.45}"/>')
    # plafond : poutres
    for d in ds[1:]:
        y = VPY - 300 / d
        g.append(f'<line x1="{VPX-550/d:.1f}" y1="{y:.1f}" x2="{VPX+550/d:.1f}" y2="{y:.1f}" stroke="{ink}" stroke-width="{7/d+1:.1f}" opacity="{0.35 if hum else 0.7}"/>')
    # mur gauche : fenêtres en ogive + rayons
    for i in range(4):
        d0, d1 = 1.22 + i * 0.82, 1.72 + i * 0.82
        # rayon de lumière sur le sol
        a, b = P("L", 1 / d0, 0.66), P("L", 1 / d1, 0.66)
        fa = (VPX - 60 / d0 + 40, VPY + 320 / d0)
        fb = (VPX - 60 / d1 + 40, VPY + 320 / d1)
        fa0 = (VPX - 400 / d0, VPY + 320 / d0)
        fb0 = (VPX - 400 / d1, VPY + 320 / d1)
        g.append(poly([a, b, fb, fa], fill=rayon, opacity=0.34 if hum else 0.13))
        g.append(poly([fa0, fb0, fb, fa], fill=rayon, opacity=0.42 if hum else 0.16))
        g.append(ogive("L", d0 - 0.05, d1 + 0.05, 0.31, 0.68, 0.19, fill=ink))
        g.append(ogive("L", d0, d1, 0.32, 0.66, 0.16, fill=ciel))
        mid = (d0 + d1) / 2
        x1, y1 = P("L", 1 / mid, 0.17)
        x2, y2 = P("L", 1 / mid, 0.66)
        g.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{ink}" stroke-width="{5/mid:.1f}"/>')
        x1, y1 = P("L", 1 / d0, 0.47)
        x2, y2 = P("L", 1 / d1, 0.47)
        g.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{ink}" stroke-width="{4/mid:.1f}"/>')
    g.append(wall_quad("L", 1.0, 4.58, 0.80, 0.83, fill=ink, opacity=0.55))
    # mur droit
    if hum:
        cols = [H["moutarde"], H["sapin"], H["moutarde"], H["brique"], H["moutarde"], H["sapin"], H["moutarde"], H["sapin"]]
        for i in range(8):
            d0, d1 = 1.12 + i * 0.42, 1.12 + (i + 1) * 0.42 - 0.03
            g.append(wall_quad("R", d0, d1, 0.36, 0.96, fill=cols[i], stroke=ink, stroke_width=round(3.2 / d0, 1), stroke_linejoin="round"))
            g.append(wall_quad("R", d0 + 0.08, d1 - 0.08, 0.42, 0.50, fill=ink, opacity=0.45))
            hx, hy = P("R", 1 / (d1 - 0.07), 0.68)
            g.append(f'<circle cx="{hx:.1f}" cy="{hy:.1f}" r="{4.5/d0:.1f}" fill="{H["creme"]}" stroke="{ink}" stroke-width="{1.6/d0:.1f}"/>')
        g.append(wall_quad("R", 1.6, 3.2, 0.12, 0.27, fill=H["creme"], stroke=ink, stroke_width=2, opacity=0.95))
        for k in range(5):
            g.append(wall_quad("R", 1.7 + k * 0.28, 1.9 + k * 0.28, 0.15, 0.24, fill=[H["brique"], H["sapin"], H["moutarde"], H["lumiere"], H["brique"]][k], opacity=0.85))
    else:
        g.append(wall_quad("R", 1.0, 4.58, 0.58, 1.0, fill=F["ardoise"], stroke=ink, stroke_width=2))
        for i in range(7):
            d0, d1 = 1.1 + i * 0.5, 1.1 + i * 0.5 + 0.36
            g.append(wall_quad("R", d0, d1, 0.63, 0.94, fill="none", stroke=F["brume"], stroke_width=round(2.4 / d0, 1)))
        for i, dd in enumerate((1.9, 3.4)):  # portes de classe
            g.append(ogive("R", dd - 0.03, dd + 0.52, 0.34, 1.0, 0.12, fill=ink))
            g.append(ogive("R", dd + 0.03, dd + 0.46, 0.36, 1.0, 0.10, fill="#232b36"))
        for dd in (1.45, 2.85, 4.1):  # appliques à bougie, seule couleur vive
            x, y = P("R", 1 / dd, 0.44)
            k = 1 / dd
            g.append(f'<circle cx="{x:.1f}" cy="{y-20*k:.1f}" r="{120*k:.1f}" fill="url(#lueur)"/>')
            g.append(f'<rect x="{x-5*k:.1f}" y="{y:.1f}" width="{10*k:.1f}" height="{34*k:.1f}" fill="{F["os"]}" stroke="{ink}" stroke-width="{2*k:.1f}"/>')
            g.append(f'<path d="M{x:.1f} {y-34*k:.1f} C{x+13*k:.1f} {y-14*k:.1f} {x+11*k:.1f} {y:.1f} {x:.1f} {y:.1f} C{x-11*k:.1f} {y:.1f} {x-13*k:.1f} {y-14*k:.1f} {x:.1f} {y-34*k:.1f} Z" fill="{F["flamme"]}"/>')
            g.append(f'<path d="M{x:.1f} {y-17*k:.1f} C{x+6*k:.1f} {y-7*k:.1f} {x+5*k:.1f} {y:.1f} {x:.1f} {y:.1f} C{x-5*k:.1f} {y:.1f} {x-6*k:.1f} {y-7*k:.1f} {x:.1f} {y-17*k:.1f} Z" fill="{F["coeur"]}"/>')
            g.append(f'<path d="M{x-16*k:.1f} {y+34*k:.1f} L{x+16*k:.1f} {y+34*k:.1f} L{x+6*k:.1f} {y+50*k:.1f} L{x-6*k:.1f} {y+50*k:.1f} Z" fill="{F["etain"]}" stroke="{ink}" stroke-width="{2*k:.1f}"/>')
    # fond : porte + horloge
    dx0, dx1, dyb = VPX - 46, VPX + 46, br[1]
    porte = H["sapin"] if hum else "#1c232d"
    g.append(f'<path d="M{dx0} {dyb:.1f} L{dx0} {VPY+2} Q{VPX} {VPY-52} {dx1} {VPY+2} L{dx1} {dyb:.1f} Z" fill="{porte}" stroke="{ink}" stroke-width="3" stroke-linejoin="round"/>')
    g.append(f'<line x1="{VPX}" y1="{VPY-24}" x2="{VPX}" y2="{dyb:.1f}" stroke="{ink}" stroke-width="2"/>')
    if hum:
        g.append(f'<path d="M{dx0+10} {VPY+8} Q{VPX} {VPY-34} {dx1-10} {VPY+8} Z" fill="{H["lumiere"]}" stroke="{ink}" stroke-width="2"/>')
    cy = bl[1] + 22
    g.append(f'<circle cx="{VPX}" cy="{cy:.1f}" r="15" fill="{H["creme"] if hum else F["os"]}" stroke="{ink}" stroke-width="3"/>')
    am, ah = math.radians(59 * 6 - 90), math.radians((3 + 59 / 60) * 30 - 90)
    g.append(f'<line x1="{VPX}" y1="{cy:.1f}" x2="{VPX+10*math.cos(am):.1f}" y2="{cy+10*math.sin(am):.1f}" stroke="{ink}" stroke-width="1.8"/>')
    g.append(f'<line x1="{VPX}" y1="{cy:.1f}" x2="{VPX+7*math.cos(ah):.1f}" y2="{cy+7*math.sin(ah):.1f}" stroke="{ink}" stroke-width="2.4"/>')
    # brume de fond
    g.append(f'<rect width="{SW}" height="{SH}" fill="url(#brume-{world})"/>')
    # personnages : petits dans un grand décor
    base = VPY + 320 / 1.9
    hh = 250 / 1.9
    g.append(f'<ellipse cx="505" cy="{base+3:.1f}" rx="62" ry="7" fill="{ink}" opacity="0.28"/>')
    if hum:
        g.append(figure(470, base, hh, "sam"))
        g.append(figure(540, base, hh * 0.96, "ines"))
    else:
        g.append(figure(470, base, hh, "sam", "fantome", sil=F["encre"]))
        g.append(figure(540, base, hh * 0.96, "ines", "fantome", sil=F["encre"]))
    ab, ahh = VPY + 320 / 3.1, 250 / 3.1
    g.append(figure(640, ab, ahh * 1.05, "adele", world))
    # vignette + grain
    g.append(f'<rect width="{SW}" height="{SH}" fill="url(#vignette)"/>')
    return "\n".join(g)


DEFS = f'''
<defs>
  <pattern id="hach-fantome" width="7" height="7" patternUnits="userSpaceOnUse" patternTransform="rotate(38)">
    <line x1="0" y1="0" x2="0" y2="7" stroke="{F["encre"]}" stroke-width="2.2"/></pattern>
  <pattern id="hach-humain" width="9" height="9" patternUnits="userSpaceOnUse" patternTransform="rotate(-38)">
    <line x1="0" y1="0" x2="0" y2="9" stroke="{H["encre"]}" stroke-width="1.6"/></pattern>
  <pattern id="hach-croise" width="6" height="6" patternUnits="userSpaceOnUse">
    <path d="M0 0L6 6M6 0L0 6" stroke="{F["encre"]}" stroke-width="1.1"/></pattern>
  <radialGradient id="lueur"><stop offset="0" stop-color="{F["flamme"]}" stop-opacity="0.55"/>
    <stop offset="0.45" stop-color="{F["flamme"]}" stop-opacity="0.16"/><stop offset="1" stop-color="{F["flamme"]}" stop-opacity="0"/></radialGradient>
  <radialGradient id="vignette" cx="0.5" cy="0.48" r="0.75"><stop offset="0.55" stop-color="#000" stop-opacity="0"/>
    <stop offset="1" stop-color="#0a0d14" stop-opacity="0.42"/></radialGradient>
  <linearGradient id="brume-fantome" x1="0" y1="0" x2="0" y2="1"><stop offset="0.3" stop-color="{F["givre"]}" stop-opacity="0"/>
    <stop offset="0.52" stop-color="{F["givre"]}" stop-opacity="0.2"/><stop offset="0.8" stop-color="{F["givre"]}" stop-opacity="0"/></linearGradient>
  <linearGradient id="brume-humain" x1="0" y1="0" x2="0" y2="1"><stop offset="0.3" stop-color="{H["lumiere"]}" stop-opacity="0"/>
    <stop offset="0.5" stop-color="{H["lumiere"]}" stop-opacity="0.22"/><stop offset="0.8" stop-color="{H["lumiere"]}" stop-opacity="0"/></linearGradient>
  <filter id="encre" x="-2%" y="-2%" width="104%" height="104%">
    <feTurbulence type="fractalNoise" baseFrequency="0.035" numOctaves="2" seed="7" result="n"/>
    <feDisplacementMap in="SourceGraphic" in2="n" scale="3.2"/></filter>
  <filter id="grain" x="0" y="0" width="100%" height="100%">
    <feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" seed="3"/>
    <feColorMatrix values="0 0 0 0 0.08  0 0 0 0 0.07  0 0 0 0 0.06  0 0 0 -1.5 1.02"/></filter>
  <clipPath id="cadre"><rect width="{SW}" height="{SH}" rx="6"/></clipPath>
</defs>
<style>
  text{{fill:#1d1b18}}
  .didot{{font-family:Didot,"Bodoni 72","Times New Roman",serif}}
  .fut{{font-family:Futura,"Avenir Next","Helvetica Neue",sans-serif}}
  .cap{{font-family:Futura,"Avenir Next",sans-serif;font-size:15px;letter-spacing:2.6px;font-weight:500}}
  .body{{font-family:"Avenir Next","Helvetica Neue",sans-serif;font-size:17px}}
  .small{{font-family:"Avenir Next","Helvetica Neue",sans-serif;font-size:13.5px;fill:#5a544b}}
  .hex{{font-family:Menlo,monospace;font-size:11.5px;fill:#6b655d}}
</style>
'''


def framed(world, x, y):
    return (f'<g transform="translate({x} {y})"><g clip-path="url(#cadre)">'
            f'<g filter="url(#encre)">{scene(world)}</g>'
            f'<rect width="{SW}" height="{SH}" filter="url(#grain)" opacity="0.5"/></g>'
            f'<rect width="{SW}" height="{SH}" rx="6" fill="none" stroke="#1d1b18" stroke-width="2.5"/></g>')


def swrow(pal, x, y, w=62, names=True):
    out = []
    for i, (k, v) in enumerate(pal.items()):
        cx = x + i * (w + 6)
        out.append(f'<rect x="{cx}" y="{y}" width="{w}" height="{w}" fill="{v}" stroke="#1d1b1822"/>')
        if names:
            out.append(f'<text x="{cx}" y="{y+w+17}" class="small" style="font-size:12px;fill:#1d1b18">{k}</text>')
            out.append(f'<text x="{cx}" y="{y+w+32}" class="hex">{v}</text>')
    return "\n".join(out)


def lerp(a, b, t):
    a, b = a.lstrip("#"), b.lstrip("#")
    return "#" + "".join(f"{round(int(a[i:i+2],16)+(int(b[i:i+2],16)-int(a[i:i+2],16))*t):02x}" for i in (0, 2, 4))


def board():
    W, HH = 2400, 1700
    p = [f'<rect width="{W}" height="{HH}" fill="{PAPIER}"/>', DEFS]
    # en-tête
    p.append('<text x="70" y="128" class="didot" style="font-size:78px">Sam &amp; Inès <tspan style="font-style:italic">et la</tspan> Boucle Temporelle</text>')
    p.append('<text x="2330" y="96" text-anchor="end" class="cap">PLANCHE DE DIRECTION ARTISTIQUE · V1</text>')
    p.append('<text x="2330" y="122" text-anchor="end" class="cap" style="fill:#5a544b">CONVERGENCE LAB · 14.12.2026</text>')
    p.append('<line x1="70" y1="160" x2="2330" y2="160" stroke="#1d1b18" stroke-width="2.5"/>')
    p.append('<text x="70" y="205" class="didot" style="font-size:30px;font-style:italic">Une seule plaque, deux tirages.</text>')
    p.append('<text x="560" y="203" class="body">Le même couloir, imprimé deux fois : 1891 en gravure froide, où seule la flamme a une couleur ; aujourd’hui en sérigraphie chaude, où seul ce qui vient de 1891 est violet.</text>')
    # images clés
    p.append(framed("fantome", 70, 250))
    p.append(framed("humain", 1230, 250))
    p.append('<text x="70" y="902" class="cap">1891 · MONDE FANTÔME — GRAVURE, HACHURES, ENCRE FROIDE, FLAMME ORANGE</text>')
    p.append('<text x="1230" y="902" class="cap">AUJOURD’HUI · MONDE HUMAIN — APLATS CHAUDS, LUMIÈRE DE FENÊTRE, 15 H 59</text>')
    p.append('<text x="1200" y="560" text-anchor="middle" class="didot" style="font-size:34px;font-style:italic" transform="rotate(-90 1200 560)">même géométrie</text>')
    p.append('<line x1="70" y1="935" x2="2330" y2="935" stroke="#1d1b18" stroke-width="1"/>')

    y0 = 985
    # A — couleur
    p.append(f'<text x="70" y="{y0}" class="cap">01 · COULEUR</text>')
    p.append(swrow(F, 70, y0 + 22))
    p.append(swrow(H, 70, y0 + 142))
    p.append(swrow(LIEN, 70, y0 + 262))
    p.append(f'<text x="290" y="{y0+290}" class="small"><tspan x="290" dy="0">Le lien. Une troisième couleur, hors des deux mondes :</tspan><tspan x="290" dy="19">Adèle vue d’aujourd’hui, la trotteuse de l’horloge,</tspan><tspan x="290" dy="19">ce que Sam et Inès ont déjà touché dans une boucle.</tspan></text>')
    # script couleur
    p.append(f'<text x="70" y="{y0+400}" class="cap">02 · SCRIPT COULEUR DE LA BOUCLE, 9 H → 16 H</text>')
    hum_keys = ["#cfe0e6", "#f3e7cf", "#ffe9a8", "#ffd889", "#f6c36a", "#eea552", "#dd8244", "#b8613f"]
    fan_keys = [lerp("#9aa8b6", "#141a24", i / 7) for i in range(8)]
    for i in range(8):
        x = 70 + i * 70
        p.append(f'<rect x="{x}" y="{y0+420}" width="70" height="58" fill="{hum_keys[i]}"/>')
        p.append(f'<rect x="{x}" y="{y0+478}" width="70" height="58" fill="{fan_keys[i]}"/>')
        p.append(f'<circle cx="{x+35}" cy="{y0+507}" r="{3+i*0.9:.1f}" fill="{F["flamme"]}"/>')
        p.append(f'<text x="{x+35}" y="{y0+556}" text-anchor="middle" class="hex">{9+i} h</text>')
    p.append(f'<text x="70" y="{y0+584}" class="small"><tspan x="70" dy="0">Le jour chauffe d’heure en heure pendant que 1891 s’assombrit et que la flamme grandit.</tspan><tspan x="70" dy="19">À 16 h, la sonnerie : retour brutal à la première case. Le joueur lit l’heure à la couleur.</tspan></text>')

    # B — trait, matière, typographie
    bx = 700
    p.append(f'<text x="{bx}" y="{y0}" class="cap">03 · TRAIT ET MATIÈRE</text>')
    sw = [("hachure 38°", "url(#hach-fantome)", F["givre"]), ("hachure croisée", "url(#hach-croise)", F["brume"]),
          ("aplat + grain", None, H["moutarde"]), ("trame chaude", "url(#hach-humain)", H["creme"])]
    for i, (lab, fill, bg) in enumerate(sw):
        x = bx + i * 122
        p.append(f'<rect x="{x}" y="{y0+22}" width="110" height="110" fill="{bg}"/>')
        if fill:
            p.append(f'<rect x="{x}" y="{y0+22}" width="110" height="110" fill="{fill}" opacity="0.8"/>')
        p.append(f'<rect x="{x}" y="{y0+22}" width="110" height="110" filter="url(#grain)" opacity="0.6"/>')
        p.append(f'<rect x="{x}" y="{y0+22}" width="110" height="110" fill="none" stroke="#1d1b18" stroke-width="1.5"/>')
        p.append(f'<text x="{x}" y="{y0+152}" class="small">{lab}</text>')
    p.append(f'<text x="{bx}" y="{y0+186}" class="small"><tspan x="{bx}" dy="0">1891 : l’ombre se hachure, jamais de dégradé.</tspan><tspan x="{bx}" dy="19">Aujourd’hui : aplats francs, ombre tramée légère.</tspan><tspan x="{bx}" dy="19">Partout : contour qui tremble, grain de papier imprimé.</tspan></text>')
    p.append(f'<text x="{bx}" y="{y0+272}" class="cap">04 · FORMES</text>')
    p.append(f'<path d="M{bx} {y0+400} L{bx} {y0+330} Q{bx+45} {y0+262} {bx+90} {y0+330} L{bx+90} {y0+400} Z" fill="{F["ardoise"]}" stroke="{F["encre"]}" stroke-width="3"/>')
    p.append(f'<rect x="{bx+130}" y="{y0+290}" width="90" height="110" fill="{H["moutarde"]}" stroke="{H["encre"]}" stroke-width="3"/>')
    p.append(f'<circle cx="{bx+325}" cy="{y0+345}" r="52" fill="none" stroke="{LIEN["lien"]}" stroke-width="5"/>')
    p.append(f'<text x="{bx}" y="{y0+424}" class="small">ogive · 1891</text><text x="{bx+130}" y="{y0+424}" class="small">rectangle · auj.</text><text x="{bx+272}" y="{y0+424}" class="small">cercle · la boucle</text>')
    p.append(f'<text x="{bx}" y="{y0+478}" class="cap">05 · TYPOGRAPHIE</text>')
    p.append(f'<text x="{bx}" y="{y0+536}" class="didot" style="font-size:50px">Adèle, <tspan style="font-style:italic">1891</tspan></text>')
    p.append(f'<text x="{bx}" y="{y0+562}" class="small">Didot : titres, voix du passé, lettrage BD d’époque</text>')
    p.append(f'<text x="{bx}" y="{y0+610}" class="fut" style="font-size:34px;letter-spacing:5px">15:59 → 09:00</text>')
    p.append(f'<text x="{bx}" y="{y0+634}" class="small">Futura : interface du jeu, horloge, voix d’aujourd’hui</text>')

    # C — personnages
    cx0 = 1250
    p.append(f'<text x="{cx0}" y="{y0}" class="cap">06 · PERSONNAGES — FICHES DE RÉFÉRENCE V0</text>')
    p.append(f'<rect x="{cx0}" y="{y0+22}" width="560" height="560" fill="#e6dcc8"/>')
    p.append(f'<rect x="{cx0+372}" y="{y0+22}" width="188" height="560" fill="{F["ardoise"]}"/>')
    p.append(f'<rect x="{cx0+372}" y="{y0+22}" width="188" height="560" fill="url(#hach-fantome)" opacity="0.4"/>')
    p.append(f'<g filter="url(#encre)">{figure(cx0+100, y0+545, 440, "sam")}{figure(cx0+275, y0+545, 422, "ines")}{figure(cx0+466, y0+545, 430, "adele", "fantome")}</g>')
    p.append(f'<rect x="{cx0}" y="{y0+22}" width="560" height="560" filter="url(#grain)" opacity="0.45"/>')
    p.append(f'<rect x="{cx0}" y="{y0+22}" width="560" height="560" fill="none" stroke="#1d1b18" stroke-width="2"/>')
    for i, (n, d) in enumerate((("SAM", "bas sapin, mèche"), ("INÈS", "bas moutarde, carnet"), ("ADÈLE", "robe 1891, sans pieds"))):
        x = cx0 + (8, 190, 380)[i]
        p.append(f'<text x="{x}" y="{y0+606}" class="cap" style="font-size:14px">{n}</text><text x="{x}" y="{y0+626}" class="small" style="font-size:12px">{d}</text>')
    p.append(f'<text x="{cx0}" y="{y0+656}" class="small">Couleurs et rôles à valider par l’équipe. Lisibles à 40 px de haut.</text>')

    # D — accessoires
    dx = 1860
    p.append(f'<text x="{dx}" y="{y0}" class="cap">07 · ACCESSOIRES</text>')
    props = [("fantome_candelabre", "candélabre"), ("fantome_livre_plume", "livre et plume"), ("fantome_grille", "grille"),
             ("humain_casier", "casier"), ("humain_horloge_hall", "horloge du hall"), ("fantome_pupitre", "pupitre")]
    for i, (name, lab) in enumerate(props):
        x, y = dx + (i % 3) * 158, y0 + 22 + (i // 3) * 200
        bg = "#dfe2e0" if name.startswith("fantome") else "#f3e2c0"
        p.append(f'<rect x="{x}" y="{y}" width="148" height="160" fill="{bg}"/>')
        p.append(f'<g transform="translate({x+10} {y+16}) scale(0.5)" filter="url(#encre)">{BA.inner(BA.ASSETS[name])}</g>')
        p.append(f'<rect x="{x}" y="{y}" width="148" height="160" filter="url(#grain)" opacity="0.45"/>')
        p.append(f'<text x="{x}" y="{y+178}" class="small" style="font-size:12px">{lab}</text>')
    p.append(f'<text x="{dx}" y="{y0+440}" class="cap">08 · RÉFÉRENCES ET GARDE-FOUS</text>')
    refs = ["On retient : de petits personnages dans un grand décor (Oxenfree,",
            "d’après Le Chant de la mer) ; la gravure d’illustration du XIXe ;",
            "l’affiche sérigraphiée à peu de couleurs.",
            "On refuse : le « dark academia » de banque d’images, le bleu-orange",
            "partout, toute ressemblance avec une école de sorciers.",
            "Droits : tout est dessiné pour le projet. Aucune image du",
            "moodboard n’est reprise, aucun « dans le style de »."]
    for i, t in enumerate(refs):
        p.append(f'<text x="{dx}" y="{y0+468+i*21}" class="small">{t}</text>')
    p.append(f'<text x="{dx}" y="{y0+640}" class="small" style="fill:{LIEN["lien"]}">Violet : repris de la zone « Amour » du Miro.</text>')
    return BA.svg("\n".join(p), W, HH)


(HERE / "planche_DA_v1.svg").write_text(board(), encoding="utf-8")
for w in ("fantome", "humain"):
    s = BA.svg(DEFS + f'<g clip-path="url(#cadre)"><g filter="url(#encre)">{scene(w)}</g><rect width="{SW}" height="{SH}" filter="url(#grain)" opacity="0.5"/></g>', SW, SH)
    (HERE / f"couloir_{w}.svg").write_text(s, encoding="utf-8")
for who in ("sam", "ines", "adele"):
    s = BA.svg(DEFS + f'<g filter="url(#encre)">{figure(128, 500, 470, who, "fantome" if who == "adele" else "humain")}</g>', 256, 512)
    (HERE / "svg" / f"perso_{who}.svg").write_text(s, encoding="utf-8")
print("planche ok")
