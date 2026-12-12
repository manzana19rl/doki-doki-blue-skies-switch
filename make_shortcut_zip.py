import pathlib, zipfile

src = pathlib.Path("sd")
dst = pathlib.Path(r"D:\descargas\BlueSkies-AccesoDirecto.zip")
with zipfile.ZipFile(dst, "w", zipfile.ZIP_DEFLATED) as z:
    z.write(src / "switch" / "BlueSkies.nro", "switch/BlueSkies.nro")
    z.write(src / "LEEME.txt", "LEEME-ATAJO.txt")
print(dst, dst.stat().st_size // 1024, "KB")
