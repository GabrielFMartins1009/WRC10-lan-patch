"""
Patch do WRC10.exe para escolher a camada de rede do multiplayer.

Modos:
  steam -> ignora o online da Nacon (KtOS) e usa a camada Steam (RaknetPlateformLayerSteam)
  lan   -> forca a camada LAN (broadcast 255.255.255.255), exige VPN tipo ZeroTier/Radmin
  restaurar -> volta o arquivo ao original a partir do backup

Uso (com o jogo FECHADO):
  python patch_wrc10.py "CAMINHO\\WRC10.exe" steam
"""
import hashlib, shutil, sys, os

SHA_ORIGINAL = "f99aaeb2ed4fe8ab294079bd7871600a69a5ecbe24439a848705076a318129f6"

PATCHES = {
    # 0x140F8C67A: je (74 44) -> jmp (EB 44): sempre pula o KtOS e cai na camada Steam
    "steam": (0xF8BC7A, bytes.fromhex("7444"), bytes.fromhex("EB44")),
    # 0x140F8C62F: je (74 42) -> nop nop: sempre cria a camada LAN
    "lan":   (0xF8BC2F, bytes.fromhex("7442"), bytes.fromhex("9090")),
}

def sha256(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for bloco in iter(lambda: f.read(1 << 20), b""):
            h.update(bloco)
    return h.hexdigest()

def main():
    if len(sys.argv) != 3 or sys.argv[2] not in ("steam", "lan", "restaurar"):
        print(__doc__); sys.exit(1)
    exe, modo = sys.argv[1], sys.argv[2]
    bak = exe + ".original.bak"

    if modo == "restaurar":
        if not os.path.exists(bak):
            print("Backup nao encontrado. Use 'Verificar integridade dos arquivos' na Steam."); sys.exit(1)
        shutil.copy2(bak, exe); print("Restaurado do backup."); return

    if not os.path.exists(bak):
        if sha256(exe) != SHA_ORIGINAL:
            print("ERRO: este WRC10.exe nao e a versao analisada (hash diferente). Nada foi alterado.")
            print("Se ja foi patcheado antes, rode 'restaurar' ou verifique a integridade na Steam.")
            sys.exit(1)
        shutil.copy2(exe, bak); print("Backup criado:", bak)
    else:
        shutil.copy2(bak, exe)  # sempre parte do original
        print("Partindo do backup original.")

    off, antes, depois = PATCHES[modo]
    with open(exe, "r+b") as f:
        f.seek(off)
        atual = f.read(len(antes))
        if atual != antes:
            print(f"ERRO: bytes inesperados em {hex(off)}: {atual.hex()} (esperado {antes.hex()})"); sys.exit(1)
        f.seek(off); f.write(depois)
    print(f"OK: modo '{modo}' aplicado ({antes.hex()} -> {depois.hex()} em {hex(off)}).")

if __name__ == "__main__":
    main()
