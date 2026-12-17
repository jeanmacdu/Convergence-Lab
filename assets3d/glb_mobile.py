"""Copies allégées des modèles pour téléphones et tablettes : mêmes maillages, textures réduites.

Les atlas des décors (4096 x 4096) demandent plus de 2 Go de mémoire vidéo : Safari mobile ferme la page.
Ici, toute image de 2048 px ou plus est ramenée à 1024 px, les autres à 512 px au plus.
  python3 glb_mobile.py web web/mobile
"""
import sys, os, io, json, struct, glob
from PIL import Image

SRC, DST = sys.argv[1], sys.argv[2]; os.makedirs(DST, exist_ok=True)
def cible(c): return 1024 if c >= 2048 else min(c, 512)
for f in sorted(glob.glob(SRC + "/*.glb")):
    b = open(f, "rb").read(); l = struct.unpack("<I", b[12:16])[0]; j = json.loads(b[20:20 + l]); d0 = 20 + l + 8
    vues = [b[d0 + v.get("byteOffset", 0): d0 + v.get("byteOffset", 0) + v["byteLength"]] for v in j["bufferViews"]]
    for im in j.get("images", []):
        k = im["bufferView"]; img = Image.open(io.BytesIO(vues[k])); c = max(img.size); t = cible(c)
        if t >= c: continue
        img = img.resize((max(1, img.width * t // c), max(1, img.height * t // c)), Image.LANCZOS); o = io.BytesIO()
        if im.get("mimeType") == "image/png": img.save(o, "PNG", optimize=True)
        else: img.convert("RGB").save(o, "JPEG", quality=86, optimize=True)
        vues[k] = o.getvalue()
    bin_ = bytearray()
    for v, d in zip(j["bufferViews"], vues):
        while len(bin_) % 4: bin_.append(0)
        v["byteOffset"] = len(bin_); v["byteLength"] = len(d); bin_ += d
    while len(bin_) % 4: bin_.append(0)
    j["buffers"][0]["byteLength"] = len(bin_)
    js = json.dumps(j, separators=(",", ":")).encode(); js += b" " * (-len(js) % 4)
    out = b"glTF" + struct.pack("<II", 2, 12 + 8 + len(js) + 8 + len(bin_)) + struct.pack("<I", len(js)) + b"JSON" + js + struct.pack("<I", len(bin_)) + b"BIN\x00" + bytes(bin_)
    open(DST + "/" + os.path.basename(f), "wb").write(out)
    print(os.path.basename(f), len(b) // 1024, "->", len(out) // 1024, "Ko")
