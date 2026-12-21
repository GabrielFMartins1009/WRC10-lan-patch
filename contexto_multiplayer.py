import re

EXE = "WRC10.exe"
data = open(EXE, "rb").read()

ascii_re = re.compile(rb"[\x20-\x7e]{3,}")
strings = [(m.start(), m.group().decode("ascii")) for m in ascii_re.finditer(data)]

# 1) Endpoints no formato "algo/algoMais" (ex.: users/login)
endpoint_re = re.compile(r"^[a-zA-Z]+/[a-zA-Z0-9]+$")
endpoints = sorted({s for _, s in strings if endpoint_re.match(s)})

# 2) Vizinhança (30 antes e 30 depois) de tudo que contém "multiplayer" ou "lobby"
keys = ["multiplayer", "lobby", "gameserver", "dedicated"]
hits = set()
for i, (_, s) in enumerate(strings):
    if any(k in s.lower() for k in keys):
        hits.update(range(max(0, i - 30), min(len(strings), i + 31)))

with open("contexto_multiplayer.txt", "w", encoding="utf-8") as f:
    f.write("=== ENDPOINTS ===\n")
    for e in endpoints:
        f.write(e + "\n")
    f.write("\n=== CONTEXTO MULTIPLAYER / LOBBY ===\n")
    last = -2
    for i in sorted(hits):
        if i != last + 1:
            f.write("-" * 60 + "\n")
        off, s = strings[i]
        f.write(f"{off:08X} {s}\n")
        last = i

print(f"Endpoints encontrados: {len(endpoints)}")
print(f"Linhas de contexto: {len(hits)}")