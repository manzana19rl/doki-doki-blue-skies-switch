import os, zipfile

src = "sd"
dst = r"D:\descargas\BlueSkies-Switch-rpynx.zip"

with zipfile.ZipFile(dst, "w", zipfile.ZIP_STORED, allowZip64=True) as z:
    for root, dirs, files in os.walk(src):
        for name in files:
            p = os.path.join(root, name)
            z.write(p, os.path.relpath(p, src))

print(dst, os.path.getsize(dst) // (1024 * 1024), "MB")
