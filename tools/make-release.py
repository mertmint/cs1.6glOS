import os, sys, zipfile, hashlib, fnmatch

if len(sys.argv) < 3:
    sys.exit("usage: make-release.py SD_HOME_PATH STEAM_HALFLIFE_PATH [OUT.zip]")
HOME = sys.argv[1]
STEAM = sys.argv[2]
OUT = sys.argv[3] if len(sys.argv) > 3 else os.path.expanduser("~/Desktop/Counter-Strike 1.6 port.zip")

PORT = os.path.join(HOME, "ports", "cstrike")
if not os.path.isdir(PORT):
    sys.exit("Bulunamadi: " + PORT)
for d in ("valve", "cstrike"):
    if not os.path.isdir(os.path.join(STEAM, d)):
        sys.exit("Steam klasoru yok: " + os.path.join(STEAM, d))

def walk(root):
    for dp, dn, fn in os.walk(root):
        for f in fn:
            p = os.path.join(dp, f)
            yield p, os.path.relpath(p, root).replace(os.sep, "/")

def md5(p):
    h = hashlib.md5()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()

idx = {}
for d in ("valve", "cstrike"):
    for p, rel in walk(os.path.join(STEAM, d)):
        idx[(d + "/" + rel).lower()] = p

SKIP_GLOB = ["cstrike/sound/*", "cstrike/media/*", "cstrike/maps/*.bsp", "cstrike/maps/*.res", "cstrike/maps/*.txt", "*.bak", ".xash_id", "user.scr", "settings.scr", "video.cfg", "opengl.cfg", "*.log", "*.orig", "config.cfg", "custom.hpk", "*.nav", "cstrike/gfx/env/*", "valve/gfx/env/*"]
SKIP_DIR = ("logs/", "save/", "downloaded/", "cstrike/logs/", "cstrike/save/", "cstrike/downloaded/", "valve/logs/", "valve/save/", "valve/downloaded/")

FORCE = ("cstrike/botprofile.db", "cstrike/maps/de_dust2.nav")
kept, dropped, bad = [], 0, []
for p, rel in walk(PORT):
    low = rel.lower()
    if low in FORCE:
        kept.append((p, "ports/cstrike/" + rel))
        continue
    if low.startswith("valve/") or not rel.isprintable():
        dropped += 1
        continue
    if low.startswith(SKIP_DIR) or any(fnmatch.fnmatch(low, g) or fnmatch.fnmatch(os.path.basename(low), g) for g in SKIP_GLOB):
        dropped += 1
        continue
    if low.split("/")[0] in ("valve", "cstrike"):
        s = idx.get(low)
        try:
            same = s and os.path.getsize(s) == os.path.getsize(p) and md5(s) == md5(p)
        except OSError:
            print("OKUNAMADI (atlandi):", rel)
            bad.append(rel)
            continue
        if same:
            dropped += 1
            continue
    kept.append((p, "ports/cstrike/" + rel))

extra = [
    (".local/share/applications/counter-strike.puppy", None),
    (".local/share/applications/counter-strike-quick.puppy", None),
    (".local/share/icons/counterstrike.jpg", None),
]
for rel, _ in extra:
    p = os.path.join(HOME, rel)
    if os.path.isfile(p):
        kept.append((p, rel))
    else:
        print("UYARI: yok:", rel)

readme = """Counter-Strike 1.6 - goodluckOS portu

Kurulum:
1) Bu zipi 7z ile SD kartin HOME bolumunun ANA KLASORUNE ac.
2) Kendi Steam Half-Life klasorundeki valve ve cstrike klasorlerini
   ports/cstrike icine kopyala (_hd klasorlerini alma).
3) Cakisma sorulursa client.so, cs.so ve menu dosyalari icin ATLA (Skip) sec.
4) Cihazda Ports > Counter-Strike 1.6 (tam oyun) ya da CS 1.6 Quick Play
   (dust_2 deathmatch, botlarla) ac.

Not: Gokyuzu siyah cikarsa gfx/env icindeki 32 bit .tga dosyalarini
24 bit RGB'ye cevir (ImageMagick: convert dosya.tga -alpha off dosya.tga).

Oyun dosyalari pakette yoktur, herkes kendi kopyasini koyar.
"""

os.makedirs(os.path.dirname(OUT), exist_ok=True)
with zipfile.ZipFile(OUT, "w", zipfile.ZIP_DEFLATED) as z:
    for p, arc in kept:
        try:
            if arc.lower().endswith("cstrike/userconfig.cfg"):
                import re
                t = open(p, encoding="utf-8", errors="replace").read()
                t = re.sub(r'(?m)^name .*$', 'name "Player"', t)
                z.writestr(arc, t)
                continue
            z.write(p, arc)
        except OSError:
            print("OKUNAMADI (atlandi):", arc)
            bad.append(arc)
    z.writestr("ports/cstrike/OKU-BENI.txt", readme)

print("Zip:", OUT)
print("Dahil:", len(kept), "dosya, cikarilan:", dropped)
print("Boyut MB:", round(os.path.getsize(OUT) / 1048576, 1))

if bad:
    print("Okunamayan dosya sayisi:", len(bad), "(SD kart hatasi olabilir)")

with zipfile.ZipFile(OUT) as z:
    names = [n.lower() for n in z.namelist()]
need = [
    "ports/cstrike/xash3d", "ports/cstrike/libxash.so", "ports/cstrike/libref_gles1.so",
    "ports/cstrike/run.sh", "ports/cstrike/cstrike/cl_dlls/client.so",
    "ports/cstrike/cstrike/dlls/cs.so", "ports/cstrike/cstrike/userconfig.cfg",
    "ports/cstrike/cstrike/listenserver.cfg", "ports/cstrike/cstrike/botprofile.db",
    "ports/cstrike/cstrike/maps/de_dust2.nav",
    ".local/share/applications/counter-strike.puppy",
    ".local/share/applications/counter-strike-quick.puppy",
    ".local/share/icons/counterstrike.jpg",
]
print("\nKontrol:")
problem = False
for n in need:
    ok = n in names
    problem |= not ok
    print("  [OK]   " if ok else "  [EKSIK]", n)
leak = [n for n in names if n.endswith((".bsp", ".wav", ".mdl", ".wad", ".spr", ".pak")) or n.startswith("ports/cstrike/valve/")]
if leak:
    problem = True
    print("  [UYARI] oyun dosyasi sizmis olabilir:", len(leak), "dosya, ornek:", leak[:3])
print("\nSONUC:", "SORUN VAR, yukaridaki satirlara bak" if (problem or bad) else "her sey yolunda")
