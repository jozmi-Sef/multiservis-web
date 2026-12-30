#!/usr/bin/env python3
"""Descarga fotos y videos del sitio actual y los aligera. Ejecutar ANTES de reemplazar WordPress.

fotos_propias/  fotos que no están en WordPress (en build.py se nombran sin carpeta)
originales/  copia intacta de cada archivo (no se sube a git; guárdela como respaldo)
media/       versiones ligeras que usa el sitio: NOMBRE.webp (grande) y NOMBRE-p.webp (pequeña)

Requiere: pip install pillow.  Para comprimir videos: ffmpeg en el PATH o su ruta en la variable FFMPEG."""
import json, os, pathlib, shutil, subprocess, sys, urllib.request
from concurrent.futures import ThreadPoolExecutor
from PIL import Image, ImageOps

RAIZ = pathlib.Path(__file__).parent
sys.path.insert(0, str(RAIZ))
import fotos

GRANDE, PEQUENA = 1280, 560   # ancho máximo en píxeles
src = (RAIZ/"build.py").read_text(encoding="utf-8")
env = {"BASE": "https://www.multiservis.com.pe/"}
exec(src[src.index("WP = BASE"):src.index("MEDIA = ROOT")], env)
ORIG, OUT = RAIZ/"originales", RAIZ/"media"
ORIG.mkdir(exist_ok=True); OUT.mkdir(exist_ok=True)
FFMPEG = os.environ.get("FFMPEG") or shutil.which("ffmpeg")

def descargar(ruta):
    if "/" not in ruta: return RAIZ/"fotos_propias"/ruta   # foto propia, no viene de WordPress
    destino = ORIG/ruta.split("/")[-1]
    if not destino.exists():
        req = urllib.request.Request(env["WP"]+ruta, headers={"User-Agent": "Mozilla/5.0"})
        datos = urllib.request.urlopen(req, timeout=120).read()
        temporal = destino.with_name(destino.name+".parcial")
        temporal.write_bytes(datos); temporal.replace(destino)
    return destino

def foto(f):
    if (OUT/f"{f.stem}.webp").exists(): return
    im = ImageOps.exif_transpose(Image.open(f))
    im = im.convert("RGBA" if im.mode in ("RGBA", "LA", "P") else "RGB")
    for ancho, sufijo in ((GRANDE, ""), (PEQUENA, "-p")):
        if sufijo and im.width <= PEQUENA: continue
        c = im.copy(); c.thumbnail((ancho, ancho*2), Image.LANCZOS)
        c.save(OUT/f"{f.stem}{sufijo}.webp", quality=78, method=5)

def video(f):
    destino = OUT/f.name
    if destino.exists(): return
    if not FFMPEG:
        print("AVISO  sin ffmpeg: se copia sin comprimir", f.name); shutil.copy(f, destino); return
    base = [FFMPEG, "-y", "-loglevel", "error", "-threads", "4"]
    temporal = OUT/(f.stem+".parcial.mp4")
    subprocess.run(base+["-i", str(f), "-vf", "scale='min(1280,iw)':'min(1280,ih)':force_original_aspect_ratio=decrease:force_divisible_by=2",
        "-c:v", "libx264", "-crf", "28", "-preset", "fast", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "96k", "-movflags", "+faststart", str(temporal)], check=True)
    temporal.replace(destino)
    cuadro = ORIG/(f.stem+"-portada.png")
    subprocess.run(base+["-ss", "1", "-i", str(f), "-frames:v", "1", str(cuadro)], check=True)
    foto(cuadro)

def procesar(ruta):
    try:
        f = descargar(ruta)
        (video if f.suffix == ".mp4" else foto)(f)
        return None
    except Exception as ex:
        return f"FALLÓ  {ruta}: {ex}"

rutas = list(dict.fromkeys(env["F"].values()))
nombres = {}
for r in rutas: nombres.setdefault(pathlib.PurePosixPath(r).stem, []).append(r)
for k, v in nombres.items():
    if len(v) > 1: sys.exit(f"Dos archivos darían el mismo nombre {k}: {v}")
with ThreadPoolExecutor(6) as ex: fallos = [x for x in ex.map(procesar, rutas) if x]
# Ancho y alto de cada foto: build.py los usa para que la página no salte al cargar
medidas = {f.name: Image.open(f).size for f in sorted(OUT.glob("*.webp"))}
(OUT/"medidas.json").write_text(json.dumps(medidas, indent=0), encoding="utf-8")
print(*fallos, sep="\n")
peso = lambda d: sum(f.stat().st_size for f in d.iterdir())/1e6
print(f"{len(rutas)-len(fallos)} de {len(rutas)} archivos. Originales {peso(ORIG):.1f} MB, sitio {peso(OUT):.1f} MB.")
print("Ahora ejecute: python3 build.py")
sys.exit(bool(fallos))
