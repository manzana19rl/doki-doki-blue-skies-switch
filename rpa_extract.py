import sys, os, zlib, pickle

src = sys.argv[1]
out = sys.argv[2]

f = open(src, "rb")
head = f.read(40)
if head.startswith(b"RPA-3.0 "):
    offset = int(head[8:24], 16)
    key = int(head[25:33], 16)
elif head.startswith(b"RPA-2.0 "):
    offset = int(head[8:24], 16)
    key = 0
else:
    raise SystemExit("unknown header %r" % head[:12])

f.seek(offset)
index = pickle.loads(zlib.decompress(f.read()), encoding="latin-1")

def unsub(v):
    if isinstance(v, tuple) and len(v) == 2:
        return (v[0] ^ key, v[1] ^ key)
    if isinstance(v, tuple) and len(v) == 3:
        return ((v[0] ^ key, v[1] ^ key), v[2])
    return (v, None)

n = 0
total = 0
for name, parts in index.items():
    parts = [unsub(p) for p in parts]
    data = b""
    for seg, prefix in parts:
        if prefix:
            data += prefix.encode("latin-1") if isinstance(prefix, str) else prefix
        off, ln = seg
        f.seek(off)
        data += f.read(ln)
    path = os.path.join(out, name)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "wb") as g:
        g.write(data)
    n += 1
    total += len(data)

f.close()
print("extracted", n, "files, %.1f MB" % (total / 1048576.0))
