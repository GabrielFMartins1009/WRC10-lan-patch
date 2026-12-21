import re

EXE = "WRC10.exe"
KEYWORDS = ["multiplayer", "server", "lobby", "session", "dedicated",
            "address", "host", "port", "\"ip\"", "connect", "region", "ktos"]

data = open(EXE, "rb").read()

# Strings ASCII (4+ caracteres) e UTF-16LE
ascii_re = re.compile(rb"[\x20-\x7e]{4,}")
utf16_re = re.compile(rb"(?:[\x20-\x7e]\x00){4,}")

strings = []
for m in ascii_re.finditer(data):
    strings.append((m.start(), "A", m.group().decode("ascii")))
for m in utf16_re.finditer(data):
    strings.append((m.start(), "U", m.group().decode("utf-16le")))
strings.sort()

with open("strings_todas.txt", "w", encoding="utf-8") as f:
    for off, t, s in strings:
        f.write(f"{off:08X} {t} {s}\n")

# Para cada string com palavra-chave, salva também as 8 vizinhas antes e depois
hits = set()
for i, (off, t, s) in enumerate(strings):
    if any(k in s.lower() for k in KEYWORDS):
        hits.update(range(max(0, i - 8), min(len(strings), i + 9)))

with open("strings_filtradas.txt", "w", encoding="utf-8") as f:
    last = -2
    for i in sorted(hits):
        if i != last + 1:
            f.write("-" * 60 + "\n")
        off, t, s = strings[i]
        f.write(f"{off:08X} {t} {s}\n")
        last = i

print(f"Total de strings: {len(strings)}")
print(f"Linhas no filtrado: {len(hits)}")
print("Contém 'multiplayer/connect'?",
      any("multiplayer/connect" in s for _, _, s in strings))
print("Contém 'ktos.kylotonn.com'?",
      any("ktos.kylotonn.com" in s for _, _, s in strings))