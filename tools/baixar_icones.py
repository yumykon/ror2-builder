"""Baixa da riskofrain2.wiki.gg os ícones que faltam e salva em icons/*.webp.
Uso (na pasta do projeto):  pip install pillow   e depois   python tools/baixar_icones.py
"""
import io, json, pathlib, sys, time, urllib.error, urllib.parse, urllib.request

try:
    from PIL import Image
except ImportError:
    sys.exit("Instale o Pillow primeiro:  pip install pillow")

ROOT = pathlib.Path(__file__).resolve().parent.parent
items = json.loads((ROOT / "data/items-en.json").read_text(encoding="utf-8"))["items"]
missing = [i for i in items if not (ROOT / i["icon"]).exists()]
def baixar(url, tentativas=6):
    req = urllib.request.Request(url, headers={"User-Agent": "ror2-builder-icons/1.0"})
    for t in range(tentativas):
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                return r.read()
        except urllib.error.HTTPError as e:
            if e.code != 429 or t == tentativas - 1:
                raise
            pedido = e.headers.get("Retry-After", "")
            espera = int(pedido) if pedido.isdigit() else 15 * (t + 1)
            print(f"    a wiki pediu uma pausa, esperando {espera}s...", flush=True)
            time.sleep(espera)

failed = []
for n, item in enumerate(missing, 1):
    name = item["name"].replace(" ", "_") + ".png"
    url = "https://riskofrain2.wiki.gg/wiki/Special:FilePath/" + urllib.parse.quote(name)
    try:
        img = Image.open(io.BytesIO(baixar(url))).convert("RGBA")
        img.save(ROOT / item["icon"], "WEBP", quality=92)
        print(f"[{n}/{len(missing)}] {item['name']}")
    except Exception as e:
        failed.append(item["name"])
        print(f"[{n}/{len(missing)}] FALHOU {item['name']}: {e}")
    time.sleep(2)
print("Pronto." if not failed else f"{len(failed)} falharam: {', '.join(failed)}")
