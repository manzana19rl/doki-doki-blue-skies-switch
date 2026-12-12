"""Arma el zip chico, solo con el atajo.

    python make_shortcut_zip.py                     # sd, BlueSkies.nro
    python make_shortcut_zip.py sd-es BlueSkiesES.nro DESTINO.zip
"""

import pathlib
import sys
import zipfile

src = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "sd")
nro = sys.argv[2] if len(sys.argv) > 2 else "BlueSkies.nro"
dst = pathlib.Path(sys.argv[3] if len(sys.argv) > 3 else r"D:\descargas\BlueSkies-AccesoDirecto.zip")

with zipfile.ZipFile(dst, "w", zipfile.ZIP_DEFLATED) as z:
    z.write(src / "switch" / nro, "switch/" + nro)
    z.write(src / "LEEME.txt", "LEEME-ATAJO.txt")
print(dst, dst.stat().st_size // 1024, "KB")
