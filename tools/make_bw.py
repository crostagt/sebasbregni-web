#!/usr/bin/env python3
"""
SEBAS BREGNI PHOTOGRAPHY — black-and-white gallery covers.

    python3 tools/make_bw.py <image> [<image> ...] --site site

Every cover gets exactly the same black-and-white treatment, so the corridor
reads as one series:
  1. luminance with Rec. 709 weights (no channel mixing per image),
  2. black and white points set at the 0.4% / 99.6% percentiles,
  3. one fixed gentle S-curve,
  4. neutral grey (no tint).
Writes images/<name>-bw-800/1600.avif|webp and adds them to the manifest.
The colour photographs are not changed.
"""
import argparse, os, sys
from PIL import Image, ImageOps
sys.path.insert(0, os.path.dirname(__file__))
import prepare_media as pm

CURVE = [round(255 * (x / 255) ** 1.0) for x in range(256)]
def s_curve(v):
    x = v / 255.0
    y = x + 0.12 * (x - 0.5) * (1 - abs(2 * x - 1))   # soft contrast around the mid-tones
    return max(0, min(255, round(y * 255)))
CURVE = [s_curve(v) for v in range(256)]

def to_bw(im):
    im = pm.to_srgb(ImageOps.exif_transpose(im))
    r, g, b = im.split()
    lum = Image.merge("RGB", (r, g, b)).convert("L", (0.2126, 0.7152, 0.0722, 0))
    lum = ImageOps.autocontrast(lum, cutoff=0.4)
    lum = lum.point(CURVE)
    return lum.convert("RGB")

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("images", nargs="+"); ap.add_argument("--site", default=os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
    a = ap.parse_args()
    img_dir = os.path.join(a.site, "images"); mpath = os.path.join(img_dir, "manifest.js")
    man = pm.load_manifest(mpath, "IMAGES")
    tmp = "/tmp/bw_tmp"; os.makedirs(tmp, exist_ok=True)
    for p in a.images:
        name = pm.slug(p) + "-bw"
        out = os.path.join(tmp, name + ".png"); to_bw(Image.open(p)).save(out)
        k, v = pm.photo(out, img_dir, [800, 1600], ("avif", "webp"))
        man[k] = v; print("  bw", k)
    pm.save_manifest(mpath, "IMAGES", man)

if __name__ == "__main__":
    main()
