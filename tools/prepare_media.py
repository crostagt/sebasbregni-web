#!/usr/bin/env python3
"""
SEBAS BREGNI PHOTOGRAPHY — prepare photographs and films for the website.

    python3 tools/prepare_media.py <folder-with-originals> [--site site]

Photographs (.jpg .jpeg .png .tif .tiff .webp .heic*):
    images/<name>-<width>.avif / .webp / .jpg at 640, 1024, 1600 and 2400 px
    (never wider than the original), converted to sRGB, metadata removed.
Films (.mov .mp4 .m4v):  needs ffmpeg and ffprobe installed
    videos/<name>-1080.mp4 and -720.mp4 (H.264, starts playing before it has
    fully downloaded), plus videos/<name>-poster.jpg taken at 1 second.
Both manifests (images/manifest.js, videos/manifest.js) are updated, so the
site knows each file's real size and dominant colour.

The originals are only read, never changed. Nothing is retouched: the web
versions are resized and compressed copies.
<name> is the original file name in lowercase with spaces turned into dashes.
* HEIC needs: pip install pillow-heif
"""
import argparse, io, json, os, re, shutil, subprocess, sys
from PIL import Image, ImageOps

WIDTHS = [640, 1024, 1600, 2400]
PHOTO = {".jpg", ".jpeg", ".png", ".tif", ".tiff", ".webp", ".heic", ".heif"}
FILM = {".mov", ".mp4", ".m4v"}

try:
    import pillow_heif; pillow_heif.register_heif_opener()
except Exception:
    pass


def slug(path):
    s = os.path.splitext(os.path.basename(path))[0].lower()
    s = re.sub(r"[^a-z0-9]+", "-", s).strip("-")
    return s or "untitled"


def load_manifest(path, var):
    if not os.path.exists(path):
        return {}
    txt = open(path, encoding="utf-8").read()
    m = re.search(r"=\s*(\{.*\})\s*;?\s*$", txt, re.S)
    return json.loads(m.group(1)) if m else {}


def save_manifest(path, var, data):
    with open(path, "w", encoding="utf-8") as f:
        f.write("window.%s = %s;\n" % (var, json.dumps(data, indent=1, sort_keys=True)))


def to_srgb(im):
    icc = im.info.get("icc_profile")
    if icc:
        try:
            from PIL import ImageCms
            src = ImageCms.ImageCmsProfile(io.BytesIO(icc))
            im = ImageCms.profileToProfile(im, src, ImageCms.createProfile("sRGB"), outputMode="RGB")
        except Exception:
            pass
    return im.convert("RGB")


def photo(path, out_dir, widths=None, formats=("avif","webp","jpg")):
    name = slug(path)
    im = Image.open(path)
    im = ImageOps.exif_transpose(im)
    im = to_srgb(im)
    w, h = im.size
    W_ = widths or WIDTHS
    sizes = sorted({x for x in W_ if x < w} | {min(w, W_[-1])})
    for s in sizes:
        r = im if s == w else im.resize((s, round(h * s / w)), Image.LANCZOS)
        base = os.path.join(out_dir, "%s-%d" % (name, s))
        if "avif" in formats: r.save(base + ".avif", quality=60, speed=7)
        if "webp" in formats: r.save(base + ".webp", quality=82, method=4)
        if "jpg" in formats: r.save(base + ".jpg", quality=84, optimize=True, progressive=True)
    c = im.resize((1, 1), Image.BOX).getpixel((0, 0))
    return name, {"w": w, "h": h, "c": "#%02x%02x%02x" % c, "sizes": sizes, "f": list(formats)}


def film(path, out_dir):
    if not shutil.which("ffmpeg") or not shutil.which("ffprobe"):
        print("  skipped (install ffmpeg to prepare films):", os.path.basename(path))
        return None, None
    name = slug(path)
    info = json.loads(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                                      "stream=width,height:stream_tags=rotate:format=duration", "-of", "json", path],
                                     capture_output=True, text=True, check=True).stdout)
    st = info["streams"][0]; w, h = st["width"], st["height"]
    if str(st.get("tags", {}).get("rotate", "0")) in ("90", "270", "-90"):
        w, h = h, w
    sizes = []
    for s in (1080, 720):
        if min(w, h) < s and s != 720 and sizes:
            continue
        short = min(s, min(w, h))
        vf = ("scale=-2:%d" % short) if w >= h else ("scale=%d:-2" % short)
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", path, "-vf", vf, "-c:v", "libx264", "-preset", "veryfast",
                        "-crf", "22" if s == 1080 else "24", "-pix_fmt", "yuv420p", "-movflags", "+faststart",
                        "-c:a", "aac", "-b:a", "128k", os.path.join(out_dir, "%s-%d.mp4" % (name, s))], check=True)
        sizes.append(s)
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", "1", "-i", path, "-frames:v", "1", "-vf",
                    ("scale=-2:1080" if w >= h else "scale=1080:-2"), "-q:v", "3",
                    os.path.join(out_dir, "%s-poster.jpg" % name)], check=True)
    dur = float(info.get("format", {}).get("duration", 0) or 0)
    return name, {"w": w, "h": h, "sizes": sizes, "poster": True, "duration": round(dur, 1)}


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("folder"); ap.add_argument("--site", default=os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
    ap.add_argument("--widths", default="800,1600", help="comma-separated widths")
    ap.add_argument("--formats", default="avif,webp", help="comma-separated: avif, webp, jpg (the last one is the fallback)")
    a = ap.parse_args()
    img_dir, vid_dir = os.path.join(a.site, "images"), os.path.join(a.site, "videos")
    os.makedirs(img_dir, exist_ok=True); os.makedirs(vid_dir, exist_ok=True)
    im_m = load_manifest(os.path.join(img_dir, "manifest.js"), "IMAGES")
    vi_m = load_manifest(os.path.join(vid_dir, "manifest.js"), "VIDEOS")
    files = sorted(os.path.join(a.folder, f) for f in os.listdir(a.folder) if not f.startswith("."))
    n_p = n_f = 0
    for f in files:
        ext = os.path.splitext(f)[1].lower()
        try:
            if ext in PHOTO:
                k, v = photo(f, img_dir, [int(x) for x in a.widths.split(",")], tuple(a.formats.split(","))); im_m[k] = v; n_p += 1; print("  photo  %-34s %dx%d" % (k, v["w"], v["h"]))
            elif ext in FILM:
                k, v = film(f, vid_dir)
                if k: vi_m[k] = v; n_f += 1; print("  film   %-34s %dx%d %ss" % (k, v["w"], v["h"], v["duration"]))
        except Exception as e:
            print("  could not read %s: %s" % (os.path.basename(f), e))
    save_manifest(os.path.join(img_dir, "manifest.js"), "IMAGES", im_m)
    save_manifest(os.path.join(vid_dir, "manifest.js"), "VIDEOS", vi_m)
    print("Done: %d photographs, %d films. Now set img:\"name\" or video:\"name\" in content.js." % (n_p, n_f))


if __name__ == "__main__":
    main()
