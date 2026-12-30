#!/usr/bin/env python3
"""Copia fotos y videos del sitio actual a ./media. Ejecutar ANTES de reemplazar WordPress."""
import pathlib, urllib.request, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
src = pathlib.Path(__file__).with_name("build.py").read_text(encoding="utf-8")
block = src[src.index("WP = BASE"):src.index("def m(key, path)")]
env = {"BASE": "https://www.multiservis.com.pe/"}
exec(block, env)
out = pathlib.Path(__file__).with_name("media"); out.mkdir(exist_ok=True)
import fotos
rutas = list(env["F"].values()) + [r for l in fotos.SERVICIOS.values() for r in l] + [x[1] for x in fotos.EQUIPO]
for ruta in dict.fromkeys(rutas):
    destino = out / ruta.split("/")[-1]
    try:
        req = urllib.request.Request(env["WP"] + ruta, headers={"User-Agent": "Mozilla/5.0"})
        destino.write_bytes(urllib.request.urlopen(req, timeout=60).read())
        print("ok   ", destino.name)
    except Exception as ex:
        print("FALLÓ", destino.name, ex)
try:
    from PIL import Image, ImageOps
    for f in out.iterdir():
        if f.suffix.lower() in (".jpg", ".png") and f.stat().st_size > 250_000:
            im = ImageOps.exif_transpose(Image.open(f)); im.thumbnail((1400, 1400))
            im.save(f, quality=80, optimize=True)
    print("Fotos pesadas reducidas.")
except ImportError:
    print("Opcional: pip install pillow, y repita, para aligerar las fotos.")
print("Listo. Ahora ejecute: python3 build.py")
