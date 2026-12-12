"""Crea un release en GitHub y le sube uno o mas archivos.

Usa el token que ya guardo Git Credential Manager (el mismo del git push),
asi que no hace falta pegar nada. Solo Windows/Git Bash con git instalado.

    python release.py TAG NOTAS.md ARCHIVO [ARCHIVO...]

Ejemplo:

    python release.py v1.0.1-es release-v1.0.1-es.md "D:/descargas/BlueSkies-ES-Atajo.zip"
"""

import json
import subprocess
import sys
import urllib.request
from pathlib import Path

REPO = "manzana19rl/doki-doki-blue-skies-switch"

if len(sys.argv) < 4:
    raise SystemExit(__doc__)

TAG = sys.argv[1]
NOTES = Path(sys.argv[2])
ASSETS = [Path(p) for p in sys.argv[3:]]
TITLE = NOTES.read_text(encoding="utf-8").splitlines()[0].lstrip("# ").strip()


def token():
    out = subprocess.run(
        ["git", "credential", "fill"],
        input=b"protocol=https\nhost=github.com\n\n",
        capture_output=True,
        check=True,
    ).stdout.decode()
    for line in out.splitlines():
        if line.startswith("password="):
            return line.split("=", 1)[1]
    raise SystemExit("no hay token guardado: hacé un git push primero")


def api(url, data=None, ctype="application/json", method="POST"):
    req = urllib.request.Request(url, data=data, method=method)
    req.add_header("Authorization", "Bearer " + TOKEN)
    req.add_header("Accept", "application/vnd.github+json")
    req.add_header("Content-Type", ctype)
    with urllib.request.urlopen(req) as r:
        return json.loads(r.read().decode())


TOKEN = token()

body = json.dumps(
    {
        "tag_name": TAG,
        "target_commitish": "main",
        "name": TITLE,
        "body": NOTES.read_text(encoding="utf-8"),
        "draft": False,
        "prerelease": False,
    }
).encode()

rel = api(f"https://api.github.com/repos/{REPO}/releases", body)
print("release:", rel["html_url"])

for path in ASSETS:
    up = f"https://uploads.github.com/repos/{REPO}/releases/{rel['id']}/assets?name={path.name}"
    res = api(up, path.read_bytes(), ctype="application/zip")
    print("archivo:", res["name"], res["size"], "bytes")
