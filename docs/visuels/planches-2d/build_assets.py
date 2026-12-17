"""Génère les assets vectoriels de « Sam & Inès et la Boucle Temporelle ».

Dessin original à partir des éléments listés sur le moodboard Miro
(aucune image du moodboard n'est tracée ni reprise).
Règle de couleur : monde fantôme froid, seule la flamme est orange ;
monde humain chaud, ce qui vient de 1891 apparaît en bleu froid.
"""
from pathlib import Path
import math

OUT = Path(__file__).parent / "svg"
OUT.mkdir(exist_ok=True)

# ---------------------------------------------------------------- palette
FANTOME = {
    "encre":   "#141a24",
    "ardoise": "#2f3a4a",
    "brume":   "#5d6b7d",
    "givre":   "#9aa8b6",
    "os":      "#d9dccf",
    "etain":   "#8b928f",
    "flamme":  "#f28a2e",
    "coeur":   "#ffd27a",
}
HUMAIN = {
    "encre":    "#2a2118",
    "sapin":    "#2f5d46",
    "moutarde": "#d9a62e",
    "brique":   "#b8613f",
    "creme":    "#f3e7cf",
    "lumiere":  "#ffd889",
    "pull":     "#23262b",
    "spectre":  "#8fc7ff",   # ce qui vient de 1891
}
F, H = FANTOME, HUMAIN


def ink(color, w=4):
    return f'stroke="{color}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"'


def svg(body, w=256, h=256):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" '
            f'width="{w}" height="{h}">\n{body}\n</svg>\n')


def flame(cx, y, s=1.0):
    """Flamme en goutte, base à (cx, y)."""
    h, wd = 24 * s, 10 * s
    outer = (f'M{cx},{y-h} C{cx+wd},{y-h*0.4} {cx+wd*0.9},{y} {cx},{y} '
             f'C{cx-wd*0.9},{y} {cx-wd},{y-h*0.4} {cx},{y-h} Z')
    h2, w2 = h * 0.55, wd * 0.5
    inner = (f'M{cx},{y-h2} C{cx+w2},{y-h2*0.4} {cx+w2},{y} {cx},{y} '
             f'C{cx-w2},{y} {cx-w2},{y-h2*0.4} {cx},{y-h2} Z')
    return (f'<circle cx="{cx}" cy="{y-h*0.45}" r="{26*s}" fill="{F["flamme"]}" opacity="0.16"/>'
            f'<path d="{outer}" fill="{F["flamme"]}" {ink(F["encre"],2.5)}/>'
            f'<path d="{inner}" fill="{F["coeur"]}"/>')


# ---------------------------------------------------------------- fantôme
def candelabre():
    e = F["encre"]
    g = []
    # bras (trait encre épais puis métal par-dessus)
    arms = "M128 160 C96 160 72 150 72 126 M128 160 C160 160 184 150 184 126"
    g.append(f'<path d="{arms}" fill="none" stroke="{e}" stroke-width="14" stroke-linecap="round"/>')
    g.append(f'<path d="{arms}" fill="none" stroke="{F["etain"]}" stroke-width="7" stroke-linecap="round"/>')
    # pied + tige
    g.append(f'<path d="M84 238 Q128 210 172 238 Z" fill="{F["etain"]}" {ink(e)}/>')
    g.append(f'<rect x="120" y="112" width="16" height="114" rx="4" fill="{F["etain"]}" {ink(e)}/>')
    g.append(f'<rect x="128" y="112" width="8" height="114" fill="#5f6663" opacity="0.6"/>')
    g.append(f'<ellipse cx="128" cy="176" rx="14" ry="9" fill="{F["etain"]}" {ink(e)}/>')
    # coupelles
    for cx, cy in ((72, 126), (184, 126), (128, 110)):
        g.append(f'<ellipse cx="{cx}" cy="{cy}" rx="18" ry="6" fill="{F["etain"]}" {ink(e,3)}/>')
    # bougies (cire os, ombre givre)
    for x, y, h in ((62, 84, 40), (174, 84, 40), (118, 56, 52)):
        g.append(f'<rect x="{x}" y="{y}" width="20" height="{h}" rx="2" fill="{F["os"]}" {ink(e,3)}/>')
        g.append(f'<rect x="{x+12}" y="{y+2}" width="6" height="{h-3}" fill="{F["givre"]}" opacity="0.7"/>')
        g.append(f'<path d="M{x+3} {y} q3 9 0 14" fill="none" stroke="{F["givre"]}" stroke-width="3" stroke-linecap="round"/>')
        g.append(f'<line x1="{x+10}" y1="{y}" x2="{x+10}" y2="{y-6}" {ink(e,2)}/>')
    g.append(flame(72, 78))
    g.append(flame(184, 78))
    g.append(flame(128, 50, 1.15))
    return svg("\n".join(g))


def livre_plume():
    e = F["encre"]
    g = [
        # couverture
        f'<path d="M30 94 L128 110 L226 92 L232 186 L128 206 L26 188 Z" fill="{F["ardoise"]}" {ink(e)}/>',
        # pages
        f'<path d="M40 88 Q86 88 128 104 L128 196 Q84 180 36 180 Z" fill="{F["os"]}" {ink(e,3)}/>',
        f'<path d="M216 84 Q170 86 128 104 L128 196 Q172 178 222 176 Z" fill="{F["os"]}" {ink(e,3)}/>',
        f'<path d="M128 104 L128 196 Q118 186 108 184 L110 100 Z" fill="{F["givre"]}" opacity="0.55"/>',
    ]
    for i in range(6):
        y = 112 + i * 11
        g.append(f'<path d="M52 {y-6+i} Q84 {y-4} 116 {y+6}" fill="none" stroke="{F["brume"]}" stroke-width="2" stroke-linecap="round"/>')
        if i < 4:
            g.append(f'<path d="M140 {y+4} Q172 {y-6} 206 {y-8-i}" fill="none" stroke="{F["brume"]}" stroke-width="2" stroke-linecap="round"/>')
    # plume
    g.append(f'<path d="M150 214 C176 150 206 92 238 34 C226 78 214 128 176 176 C168 186 160 198 150 214 Z" fill="{F["os"]}" {ink(e,3)}/>')
    g.append(f'<path d="M150 214 C180 150 210 90 238 34" fill="none" {ink(e,2)}/>')
    for t in (0.35, 0.5, 0.65, 0.8):
        x, y = 150 + 88 * t, 214 - 180 * t
        g.append(f'<path d="M{x:.0f} {y:.0f} l-10 6" fill="none" stroke="{F["givre"]}" stroke-width="2" stroke-linecap="round"/>')
    return svg("\n".join(g))


def pile_livres():
    e = F["encre"]
    cols = [F["ardoise"], "#4b5a6b", F["brume"], "#3e4757", "#6c7783"]
    g = []
    y = 222
    specs = [(36, 184, 0), (44, 172, -2), (30, 190, 1.5), (52, 160, -1), (46, 170, 2)]
    for (x, w, rot), c in zip(specs, cols):
        h = 30
        y -= h + 4
        cx, cy = x + w / 2, y + h / 2
        g.append(f'<g transform="rotate({rot} {cx} {cy})">'
                 f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="4" fill="{c}" {ink(e,3)}/>'
                 f'<rect x="{x+w-14}" y="{y+3}" width="10" height="{h-6}" fill="{F["os"]}" opacity="0.85"/>'
                 f'<line x1="{x+18}" y1="{y+4}" x2="{x+18}" y2="{y+h-4}" stroke="{F["os"]}" stroke-width="2"/>'
                 f'<line x1="{x+24}" y1="{y+4}" x2="{x+24}" y2="{y+h-4}" stroke="{F["os"]}" stroke-width="2"/>'
                 f'</g>')
    return svg("\n".join(g))


def pupitre():
    e = F["encre"]
    g = [
        # pieds
        f'<path d="M56 150 L50 238 M200 140 L208 238 M74 150 L72 230 M184 142 L188 230" fill="none" stroke="{e}" stroke-width="9" stroke-linecap="round"/>',
        f'<path d="M56 150 L50 238 M200 140 L208 238" fill="none" stroke="{F["brume"]}" stroke-width="4" stroke-linecap="round"/>',
        f'<path d="M52 214 L206 214" {ink(e,6)}/>',
        # caisson
        f'<path d="M44 118 L214 102 L214 146 L44 162 Z" fill="{F["ardoise"]}" {ink(e)}/>',
        # plateau incliné
        f'<path d="M36 104 L214 84 L226 104 L46 124 Z" fill="{F["brume"]}" {ink(e)}/>',
        f'<path d="M60 112 L200 96" stroke="{F["givre"]}" stroke-width="2" opacity="0.7"/>',
        # encrier
        f'<path d="M168 84 L190 82 L192 66 L170 68 Z" fill="{F["ardoise"]}" {ink(e,3)}/>',
        f'<ellipse cx="180" cy="67" rx="11" ry="3.5" fill="{e}"/>',
    ]
    return svg("\n".join(g))


def grille():
    e = F["encre"]
    fer, reflet = "#1f2733", "#46536a"
    g = [f'<rect x="20" y="40" width="26" height="200" fill="{F["brume"]}" {ink(e)}/>',
         f'<rect x="210" y="40" width="26" height="200" fill="{F["brume"]}" {ink(e)}/>',
         f'<rect x="14" y="28" width="38" height="16" fill="{F["givre"]}" {ink(e,3)}/>',
         f'<rect x="204" y="28" width="38" height="16" fill="{F["givre"]}" {ink(e,3)}/>']
    for i in range(9):
        x = 60 + i * 17
        top = 70 + abs(i - 4) * 9
        g.append(f'<line x1="{x}" y1="{top}" x2="{x}" y2="236" stroke="{fer}" stroke-width="6" stroke-linecap="round"/>')
        g.append(f'<path d="M{x-6} {top+4} L{x} {top-12} L{x+6} {top+4} Z" fill="{fer}"/>')
        g.append(f'<line x1="{x-1.5}" y1="{top+8}" x2="{x-1.5}" y2="232" stroke="{reflet}" stroke-width="1.5"/>')
    g.append(f'<path d="M50 118 Q128 74 206 118" fill="none" stroke="{fer}" stroke-width="7"/>')
    g.append(f'<path d="M50 200 L206 200" stroke="{fer}" stroke-width="7"/>')
    for cx in (92, 128, 164):
        g.append(f'<circle cx="{cx}" cy="150" r="13" fill="none" stroke="{fer}" stroke-width="5"/>')
    return svg("\n".join(g))


# ---------------------------------------------------------------- façade, deux états
def facade(world):
    if world == "humain":
        e, mur, ombre, toit, fen, porte = H["encre"], H["creme"], "#ddc9a4", "#6b4a3a", H["lumiere"], H["sapin"]
        accent = None
    else:
        e, mur, ombre, toit, fen, porte = F["encre"], F["brume"], "#4a5667", "#1f2733", "#1b222e", F["ardoise"]
        accent = F["flamme"]
    g = []
    # ailes
    for x in (24, 340):
        g.append(f'<rect x="{x}" y="104" width="148" height="130" fill="{mur}" {ink(e)}/>')
        g.append(f'<path d="M{x-8} 108 L{x+20} 70 L{x+128} 70 L{x+156} 108 Z" fill="{toit}" {ink(e)}/>')
    # corps central + tour
    g.append(f'<rect x="168" y="82" width="176" height="152" fill="{mur}" {ink(e)}/>')
    g.append(f'<rect x="168" y="82" width="176" height="14" fill="{ombre}"/>')
    g.append(f'<rect x="226" y="40" width="60" height="60" fill="{mur}" {ink(e)}/>')
    g.append(f'<path d="M218 44 L256 2 L294 44 Z" fill="{toit}" {ink(e)}/>')
    g.append(f'<circle cx="256" cy="68" r="15" fill="{H["creme"] if world=="humain" else F["os"]}" {ink(e,3)}/>')
    g.append(f'<path d="M256 68 L256 58 M256 68 L265 72" {ink(e,2.5)}/>')
    # fenêtres
    lit = []
    for row, y in enumerate((122, 176)):
        for x in list(range(40, 160, 34)) + list(range(356, 476, 34)) + [186, 302]:
            lit.append((x, y))
    for i, (x, y) in enumerate(lit):
        col = fen
        if accent and i == 5:
            col = accent
        g.append(f'<path d="M{x} {y+34} L{x} {y+8} Q{x+11} {y-4} {x+22} {y+8} L{x+22} {y+34} Z" fill="{col}" {ink(e,3)}/>')
        g.append(f'<line x1="{x+11}" y1="{y+2}" x2="{x+11}" y2="{y+34}" stroke="{e}" stroke-width="2"/>')
    # porte
    g.append(f'<path d="M232 234 L232 170 Q256 140 280 170 L280 234 Z" fill="{porte}" {ink(e)}/>')
    g.append(f'<rect x="220" y="230" width="72" height="10" fill="{ombre}" {ink(e,3)}/>')
    g.append(f'<line x1="10" y1="240" x2="502" y2="240" {ink(e,4)}/>')
    return svg("\n".join(g), 512, 256)


# ---------------------------------------------------------------- humain
def uniforme(bas, nom):
    e = H["encre"]
    p = H["pull"]
    g = [
        # pull
        f'<path d="M78 40 L104 30 L128 60 L152 30 L178 40 L214 70 L232 164 L206 170 L188 112 L188 168 L68 168 L68 112 L50 170 L24 164 L42 70 Z" fill="{p}" {ink(e)}/>',
        # liseré du col et poignets dans la couleur du bas
        f'<path d="M104 30 L128 74 L152 30" fill="none" stroke="{bas}" stroke-width="5"/>',
        f'<path d="M27 152 L51 158 M205 158 L229 152" fill="none" stroke="{bas}" stroke-width="4"/>',
        f'<rect x="68" y="158" width="120" height="10" fill="{bas}" opacity="0.9"/>',
        # col de chemise + nœud
        f'<path d="M108 32 L128 60 L118 66 L100 38 Z M148 32 L128 60 L138 66 L156 38 Z" fill="{H["creme"]}" {ink(e,2.5)}/>',
        f'<path d="M128 60 L116 52 L116 68 Z M128 60 L140 52 L140 68 Z" fill="{bas}" {ink(e,2.5)}/>',
        f'<circle cx="128" cy="60" r="4" fill="{bas}" {ink(e,2)}/>',
        # pantalon
        f'<path d="M78 180 L178 180 L182 304 L140 304 L128 220 L116 304 L74 304 Z" fill="{bas}" {ink(e)}/>',
        f'<path d="M128 186 L128 220" {ink(e,2.5)}/>',
        f'<path d="M96 190 L92 296 M160 190 L164 296" stroke="{e}" stroke-width="1.5" opacity="0.35"/>',
        f'<rect x="78" y="180" width="100" height="10" fill="{e}" opacity="0.18"/>',
    ]
    return svg("\n".join(g), 256, 320)


def casier():
    e = H["encre"]
    g = [f'<rect x="64" y="20" width="128" height="224" rx="4" fill="{H["moutarde"]}" {ink(e)}/>',
         f'<rect x="72" y="28" width="112" height="208" rx="2" fill="none" stroke="#b8871f" stroke-width="3"/>',
         f'<rect x="150" y="28" width="34" height="208" fill="#b8871f" opacity="0.35"/>']
    for i in range(5):
        y = 44 + i * 10
        g.append(f'<line x1="94" y1="{y}" x2="162" y2="{y}" stroke="{e}" stroke-width="4" stroke-linecap="round"/>')
    g.append(f'<rect x="160" y="120" width="10" height="34" rx="3" fill="{H["creme"]}" {ink(e,2.5)}/>')
    g.append(f'<rect x="104" y="196" width="48" height="20" rx="2" fill="{H["creme"]}" {ink(e,2.5)}/>')
    g.append(f'<text x="128" y="211" font-family="Helvetica Neue, Arial" font-size="13" font-weight="700" text-anchor="middle" fill="{e}">218</text>')
    return svg("\n".join(g))


def horloge():
    """Horloge du hall, arrêtée à 15 h 59."""
    e = H["encre"]
    laiton, laiton_o = "#c99a3c", "#9c742a"
    g = [f'<circle cx="128" cy="128" r="104" fill="{laiton}" {ink(e)}/>',
         f'<circle cx="128" cy="128" r="104" fill="none" stroke="{laiton_o}" stroke-width="8" stroke-dasharray="2 10"/>',
         f'<circle cx="128" cy="128" r="84" fill="{H["creme"]}" {ink(e,3)}/>']
    for i in range(60):
        a = math.radians(i * 6 - 90)
        r1 = 70 if i % 5 == 0 else 76
        w = 4 if i % 5 == 0 else 1.5
        g.append(f'<line x1="{128+r1*math.cos(a):.1f}" y1="{128+r1*math.sin(a):.1f}" '
                 f'x2="{128+80*math.cos(a):.1f}" y2="{128+80*math.sin(a):.1f}" stroke="{e}" stroke-width="{w}" stroke-linecap="round"/>')
    # 15 h 59 : grande aiguille à 59 min, petite presque sur 4
    am = math.radians(59 * 6 - 90)
    ah = math.radians((3 + 59 / 60) * 30 - 90)
    g.append(f'<line x1="128" y1="128" x2="{128+48*math.cos(ah):.1f}" y2="{128+48*math.sin(ah):.1f}" stroke="{e}" stroke-width="8" stroke-linecap="round"/>')
    g.append(f'<line x1="128" y1="128" x2="{128+70*math.cos(am):.1f}" y2="{128+70*math.sin(am):.1f}" stroke="{e}" stroke-width="5" stroke-linecap="round"/>')
    # trotteuse « spectre » : la seule touche bleue, ce qui vient de 1891
    g.append(f'<line x1="128" y1="128" x2="{128+74*math.cos(math.radians(-90)):.1f}" y2="{128+74*math.sin(math.radians(-90)):.1f}" stroke="{H["spectre"]}" stroke-width="2.5" stroke-linecap="round"/>')
    g.append(f'<circle cx="128" cy="128" r="7" fill="{e}"/>')
    return svg("\n".join(g))


ASSETS = {
    "fantome_candelabre": candelabre(),
    "fantome_livre_plume": livre_plume(),
    "fantome_pile_livres": pile_livres(),
    "fantome_pupitre": pupitre(),
    "fantome_grille": grille(),
    "ecole_facade_fantome": facade("fantome"),
    "ecole_facade_humain": facade("humain"),
    "humain_uniforme_sapin": uniforme(H["sapin"], "sapin"),
    "humain_uniforme_moutarde": uniforme(H["moutarde"], "moutarde"),
    "humain_casier": casier(),
    "humain_horloge_hall": horloge(),
}

for name, data in ASSETS.items():
    (OUT / f"{name}.svg").write_text(data, encoding="utf-8")


# ---------------------------------------------------------------- planche
def inner(svgtext):
    return svgtext.split(">", 1)[1].rsplit("</svg>", 1)[0]


def place(name, x, y, scale=1.0, label=None, w=256):
    lab = label or name
    return (f'<g transform="translate({x} {y}) scale({scale})">{inner(ASSETS[name])}</g>'
            f'<text x="{x + w*scale/2}" y="{y - 10}" class="lab">{lab}</text>')


def swatches(pal, x, y, title, dark):
    out = [f'<text x="{x}" y="{y-14}" class="h3">{title}</text>']
    for i, (k, v) in enumerate(pal.items()):
        cx = x + i * 92
        out.append(f'<rect x="{cx}" y="{y}" width="80" height="56" rx="6" fill="{v}" stroke="#00000022"/>')
        out.append(f'<text x="{cx}" y="{y+74}" class="sw">{k}</text>')
        out.append(f'<text x="{cx}" y="{y+90}" class="hex">{v}</text>')
    return "\n".join(out)


W, Hh = 1800, 1330
parts = [f'<rect width="{W}" height="{Hh}" fill="#f4efe6"/>',
         '<style>text{font-family:"Helvetica Neue",Arial,sans-serif;fill:#1d1b18}'
         '.h1{font-size:44px;font-weight:800}.h2{font-size:26px;font-weight:800;letter-spacing:3px}'
         '.h3{font-size:16px;font-weight:700;letter-spacing:1px}.lab{font-size:14px;text-anchor:middle;fill:#55504a}'
         '.sw{font-size:13px;font-weight:600}.hex{font-size:12px;fill:#6b655d}.note{font-size:16px;fill:#3a3530}</style>',
         '<text x="60" y="84" class="h1">Sam &amp; Inès et la Boucle Temporelle</text>',
         '<text x="60" y="118" class="note">Planche d’assets v0 · dessin vectoriel original d’après le moodboard Miro · lundi 14 décembre 2026</text>',
         '<text x="60" y="144" class="note">Règle de couleur : monde fantôme froid, seule la flamme est orange. Monde humain chaud, ce qui vient de 1891 apparaît en bleu froid.</text>',
         # bande fantôme
         f'<rect x="40" y="180" width="{W-80}" height="470" rx="16" fill="#e3e6e4"/>',
         '<text x="70" y="222" class="h2" style="fill:#2f3a4a">MONDE FANTÔME · 1891</text>',
         swatches(F, 1000, 220, "PALETTE FANTÔME", True),
         place("fantome_candelabre", 70, 360, 0.9, "candélabre"),
         place("fantome_livre_plume", 320, 360, 0.9, "livre et plume"),
         place("fantome_pile_livres", 570, 360, 0.9, "pile de livres"),
         place("fantome_pupitre", 820, 360, 0.9, "pupitre"),
         place("fantome_grille", 1070, 360, 0.9, "grille"),
         place("ecole_facade_fantome", 1320, 420, 0.82, "l’école, état fantôme", 512),
         # bande humain
         f'<rect x="40" y="680" width="{W-80}" height="610" rx="16" fill="#f7e9cf"/>',
         '<text x="70" y="722" class="h2" style="fill:#2f5d46">MONDE HUMAIN · AUJOURD’HUI</text>',
         swatches(H, 1000, 720, "PALETTE HUMAINE", False),
         place("humain_uniforme_sapin", 70, 870, 1.0, "uniforme · bas sapin"),
         place("humain_uniforme_moutarde", 340, 870, 1.0, "uniforme · bas moutarde"),
         place("humain_casier", 620, 920, 0.95, "casier"),
         place("humain_horloge_hall", 880, 920, 0.95, "horloge du hall · 15 h 59"),
         place("ecole_facade_humain", 1180, 940, 1.08, "l’école, état humain", 512),
         ]
(OUT.parent / "planche_assets_v0.svg").write_text(svg("\n".join(parts), W, Hh), encoding="utf-8")
print("ok", len(ASSETS), "assets")
