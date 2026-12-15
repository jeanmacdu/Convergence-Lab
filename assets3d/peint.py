"""Rendu « illustration peinte » : l'image est ramenée à quelques aplats aux bords irréguliers,
ombres un peu froides, lumières un peu chaudes. Entrée et sortie : tableau H x L x 3, sRGB entre 0 et 1."""
import numpy as np


def _flou(a, r):
    if r < 1:
        return a
    for axe in (0, 1):
        p = np.concatenate([np.repeat(np.take(a, [0], axis=axe), r + 1, axis=axe), a,
                            np.repeat(np.take(a, [-1], axis=axe), r, axis=axe)], axis=axe)
        c = np.cumsum(p, axis=axe, dtype=np.float64)
        n = a.shape[axe]
        haut = np.take(c, range(2 * r + 1, 2 * r + 1 + n), axis=axe)
        bas = np.take(c, range(0, n), axis=axe)
        a = ((haut - bas) / (2 * r + 1)).astype(np.float32)
    return a


def peindre(rgb, niveaux=7, graine=1, force=0.3, flou=None):
    h, w = rgb.shape[:2]
    r = max(1, w // 900) if flou is None else flou
    doux = _flou(rgb.astype(np.float32), r)
    lum = doux @ np.array([0.299, 0.587, 0.114], dtype=np.float32)
    rng = np.random.default_rng(graine)
    pas = max(3, w // 320)
    bruit = rng.random((h // pas + 2, w // pas + 2)).astype(np.float32)
    bruit = np.kron(bruit, np.ones((pas, pas), dtype=np.float32))[:h, :w]
    bruit = _flou(bruit[:, :, None], pas)[:, :, 0]
    q = (np.floor(lum * niveaux + (bruit - 0.5) * 0.9 * force) + 0.5) / niveaux
    q = np.clip(q, 0.5 / niveaux, 1.0)
    out = doux * (q / np.maximum(lum, 1e-3))[:, :, None]
    out += ((0.5 - q)[:, :, None] * np.array([-0.035, 0.0, 0.045], dtype=np.float32))
    return np.clip(out, 0, 1)
