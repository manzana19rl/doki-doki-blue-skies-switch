"""Arma el zip completo desde una carpeta.

    python make_zip.py                       # sd -> BlueSkies-Switch-rpynx.zip
    python make_zip.py sd-es DESTINO.zip      # otra carpeta o destino
"""

import os
import sys
import zipfile

src = sys.argv[1] if len(sys.argv) > 1 else "sd"
dst = sys.argv[2] if len(sys.argv) > 2 else r"D:\descargas\BlueSkies-Switch-rpynx.zip"

with zipfile.ZipFile(dst, "w", zipfile.ZIP_STORED, allowZip64=True) as z:
    for root, dirs, files in os.walk(src):
        for name in files:
            p = os.path.join(root, name)
            z.write(p, os.path.relpath(p, src))

print(dst, os.path.getsize(dst) // (1024 * 1024), "MB")
