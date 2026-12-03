"""Analyse une HDRI exportée par Unreal (Radiance .hdr, RGBE, latitude-longitude) : le soleil et le ciel.

Donne la position du soleil dans l'image (colonne, hauteur au-dessus de l'horizon), sa part de
l'énergie, et la luminance médiane du ciel, pour choisir l'intensité de l'HDRI Backdrop.

Usage (Python avec numpy) :
    C:/Workspace/tools/py313-cad/Scripts/python.exe -I tool/production/analyser_hdri.py fichier.hdr
"""
import json
import re
import sys

import numpy as np


def lire_hdr(chemin):
    donnees = open(chemin, "rb").read()
    fin_entete = donnees.index(b"\n\n") + 2
    ligne_taille_fin = donnees.index(b"\n", fin_entete)
    taille = donnees[fin_entete:ligne_taille_fin].decode()
    h, w = map(int, re.match(r"-Y (\d+) \+X (\d+)", taille).groups())
    brut = np.frombuffer(donnees, dtype=np.uint8, offset=ligne_taille_fin + 1)
    if brut.size == h * w * 4:
        rgbe = brut.reshape(h, w, 4).astype(np.float32)
    else:
        rgbe = np.zeros((h, w, 4), np.float32)  # RLE : décodage ligne par ligne
        i = 0
        for y in range(h):
            assert brut[i] == 2 and brut[i + 1] == 2
            i += 4
            for c in range(4):
                x = 0
                while x < w:
                    n = int(brut[i]); i += 1
                    if n > 128:
                        n -= 128
                        rgbe[y, x:x + n, c] = brut[i]; i += 1
                    else:
                        rgbe[y, x:x + n, c] = brut[i:i + n]; i += n
                    x += n
    e = rgbe[..., 3]
    facteur = np.where(e > 0, np.ldexp(1.0, (e - 136).astype(np.int32)), 0.0)
    return rgbe[..., :3] * facteur[..., None]


def main():
    img = lire_hdr(sys.argv[1])
    h, w, _ = img.shape
    lum = 0.2126 * img[..., 0] + 0.7152 * img[..., 1] + 0.0722 * img[..., 2]
    y, x = np.unravel_index(np.argmax(lum), lum.shape)
    # Centre du soleil : barycentre des pixels au-dessus de 50 % du maximum
    masque = lum > 0.5 * lum[y, x]
    ys, xs = np.nonzero(masque)
    yc, xc = ys.mean(), xs.mean()
    hauteur = 90.0 - (yc + 0.5) / h * 180.0
    # Poids d'angle solide (latitude-longitude)
    lat = np.pi / 2 - (np.arange(h) + 0.5) / h * np.pi
    poids = np.cos(lat)[:, None] * np.ones((1, w))
    energie_soleil = float((lum * poids * masque).sum() / (lum * poids).sum())
    ciel = lum[: h // 2][~masque[: h // 2]]
    # Éclairement horizontal (lux pour une intensité de 1) : somme de L·cos(zénith)·dω sur l'hémisphère haut
    d_omega = (2 * np.pi / w) * (np.pi / h) * np.cos(lat)
    sin_lat = np.clip(np.sin(lat), 0, None)
    eclairement = float((lum * (d_omega * sin_lat)[:, None]).sum())
    eclairement_soleil = float((lum * masque * (d_omega * sin_lat)[:, None]).sum())
    print(json.dumps({
        "eclairement_horizontal": round(eclairement, 3),
        "eclairement_horizontal_soleil": round(eclairement_soleil, 3),
        "intensite_pour_70000_lux": round(70000 / eclairement, 1) if eclairement else None,
        "ciel_median_cd_m2_a_cette_intensite": round(float(np.median(ciel)) * 70000 / eclairement, 0) if eclairement else None,
        "taille": [w, h],
        "soleil_colonne_px": round(float(xc), 1),
        "soleil_colonne_fraction": round(float(xc) / w, 4),
        "soleil_hauteur_deg": round(float(hauteur), 1),
        "soleil_pixels": int(masque.sum()),
        "soleil_luminance_max": round(float(lum[y, x]), 1),
        "soleil_part_energie": round(energie_soleil, 3),
        "ciel_luminance_mediane": round(float(np.median(ciel)), 4),
        "ciel_luminance_p90": round(float(np.percentile(ciel, 90)), 4),
        "sol_luminance_mediane": round(float(np.median(lum[h // 2:])), 4),
    }, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
