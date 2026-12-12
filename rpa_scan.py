import sys, zlib, pickle, collections

path = sys.argv[1]
f = open(path, "rb")
head = f.read(40)

if head.startswith(b"RPA-3.0 "):
    offset = int(head[8:24], 16)
    key = int(head[25:33], 16)
    f.seek(offset)
    index = pickle.loads(zlib.decompress(f.read()), encoding="latin-1")
    def sub(v):
        if isinstance(v, tuple) and len(v) == 2:
            return (v[0] ^ key, v[1] ^ key)
        return v
    index = {k: [sub(x) for x in v] for k, v in index.items()}
elif head.startswith(b"RPA-2.0 "):
    offset = int(head[8:24], 16)
    f.seek(offset)
    index = pickle.loads(zlib.decompress(f.read()), encoding="latin-1")
else:
    print("unknown header", head[:12])
    sys.exit(1)

f.close()

print("entries:", len(index))
ext = collections.Counter()
size = collections.Counter()
rpyc = []
for name, parts in index.items():
    e = name.rsplit(".", 1)[-1].lower() if "." in name else "(none)"
    ext[e] += 1
    for p in parts:
        if isinstance(p, tuple) and len(p) == 2:
            size[e] += p[1]
            if e == "rpyc":
                rpyc.append((name, p[0], p[1]))
            break
print("top extensions by count:")
for e, c in ext.most_common(15):
    print("  %-10s %6d  %8.1f MB" % (e, c, size[e] / 1048576.0))
print("rpyc count:", len(rpyc))
print("first rpyc names:", [n for n, o, s in rpyc[:10]])
if rpyc:
    with open(path, "rb") as g:
        name, off, ln = rpyc[0]
        g.seek(off)
        print("header of", name, ":", g.read(16))
