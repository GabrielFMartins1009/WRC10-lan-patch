# WRC 10 - Patch de multiplayer LAN

Patch para o **WRC 10 FIA World Rally Championship** (Steam) que troca a camada de rede do multiplayer, para jogar online com amigos depois que os servidores oficiais (KtOS/Nacon) foram desligados.

## Modos

| Modo | O que faz |
|---|---|
| `lan` | Força a camada LAN (broadcast). Use junto com uma VPN tipo Radmin VPN ou ZeroTier. |
| `steam` | Ignora o online da Nacon e usa a camada Steam. |
| `restaurar` | Volta o `WRC10.exe` original a partir do backup criado pelo patch. |

## Como usar

1. Feche o jogo.
2. Copie `patch_wrc10.py` (e, se quiser, `aplicar_patch_lan.bat`) para a pasta do jogo, onde está o `WRC10.exe`.
3. Rode:
   ```
   python patch_wrc10.py "CAMINHO\WRC10.exe" lan
   ```
   ou dê dois cliques em `aplicar_patch_lan.bat`.
4. Os dois jogadores aplicam o patch e entram na mesma rede da VPN.

O script confere o hash SHA-256 do executável antes de alterar qualquer coisa e cria um backup (`WRC10.exe.original.bak`). Se o hash não bater (outra versão do jogo), ele não mexe em nada.

Para voltar ao original: `python patch_wrc10.py "CAMINHO\WRC10.exe" restaurar`, ou "Verificar integridade dos arquivos" na Steam.

## Ferramentas de análise

- `extrair_strings.py` - extrai strings ASCII/UTF-16 do executável e filtra as ligadas a rede/multiplayer.
- `contexto_multiplayer.py` - lista endpoints e o contexto das strings de multiplayer/lobby.
- `decode_jwt.py` - decodifica um token JWT salvo em `connect.txt` (o token não é versionado).

## Aviso

Este repositório não contém nenhum arquivo do jogo. É preciso ter uma cópia original do WRC 10. Projeto pessoal, sem vínculo com Nacon ou KT Racing.
