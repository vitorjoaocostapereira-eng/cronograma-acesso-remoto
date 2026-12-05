#!/usr/bin/env bash
# Põe a marca Cronograma e o servidor próprio no código do RustDesk.
# Corre na raiz do código do RustDesk (é chamado automaticamente pelo GitHub Actions).
# Precisa de: CRONOGRAMA_SERVIDOR (ex.: acesso.cronograma.pt) e CRONOGRAMA_CHAVE (chave pública do servidor).
set -euo pipefail

: "${CRONOGRAMA_SERVIDOR:?Falta a variável CRONOGRAMA_SERVIDOR}"
: "${CRONOGRAMA_CHAVE:?Falta a variável CRONOGRAMA_CHAVE}"
NOME="${CRONOGRAMA_NOME:-Cronograma}"
NOME_VISIVEL="Cronograma - Acesso Remoto App"
AQUI="$(cd "$(dirname "$0")" && pwd)"
ICONES="$AQUI/icones"

# Edita um ficheiro com Python e falha se o texto esperado não existir (evita builds "sem marca" sem dar por isso).
substituir() {
  python3 - "$1" "$2" "$3" <<'PY'
import sys
f, antes, depois = sys.argv[1], sys.argv[2], sys.argv[3]
t = open(f, encoding="utf-8").read()
if antes not in t:
    sys.exit(f"ERRO: não encontrei {antes!r} em {f}")
open(f, "w", encoding="utf-8").write(t.replace(antes, depois))
print(f"ok  {f}")
PY
}

CFG=libs/hbb_common/src/config.rs
substituir "$CFG" 'RwLock::new("RustDesk".to_owned())' "RwLock::new(\"$NOME\".to_owned())"
python3 - "$CFG" "$CRONOGRAMA_SERVIDOR" "$CRONOGRAMA_CHAVE" <<'PY'
import re, sys
f, srv, key = sys.argv[1:]
t = open(f, encoding="utf-8").read()
t, n1 = re.subn(r'pub const RENDEZVOUS_SERVERS: &\[&str\] = &\[[^\]]*\];', f'pub const RENDEZVOUS_SERVERS: &[&str] = &["{srv}"];', t)
t, n2 = re.subn(r'pub const RS_PUB_KEY: &str = "[^"]*";', f'pub const RS_PUB_KEY: &str = "{key}";', t)
if n1 != 1 or n2 != 1:
    sys.exit("ERRO: não consegui trocar o servidor/chave em config.rs")
open(f, "w", encoding="utf-8").write(t)
print("ok  servidor e chave em", f)
PY

# Windows: nome do programa e da janela
substituir flutter/windows/runner/Runner.rc '"ProductName", "RustDesk"' "\"ProductName\", \"$NOME_VISIVEL\""
substituir flutter/windows/runner/Runner.rc '"FileDescription", "RustDesk Remote Desktop"' "\"FileDescription\", \"$NOME_VISIVEL\""
substituir flutter/windows/runner/main.cpp 'std::wstring app_name = L"RustDesk";' "std::wstring app_name = L\"$NOME\";"

# Ícones
cp "$ICONES"/32x32.png "$ICONES"/64x64.png "$ICONES"/128x128.png "$ICONES"/128x128@2x.png res/
cp "$ICONES"/icon.png "$ICONES"/mac-icon.png "$ICONES"/icon.ico "$ICONES"/tray-icon.ico res/
cp "$ICONES"/app_icon.ico flutter/windows/runner/resources/app_icon.ico
cp "$ICONES"/AppIcon.icns flutter/macos/Runner/AppIcon.icns
cp "$ICONES"/icon.svg flutter/assets/icon.svg
echo "ok  ícones"
python3 "$AQUI/portugues.py"
python3 "$AQUI/instalador-windows.py"
python3 "$AQUI/aspeto.py"
echo "Marca $NOME aplicada com o servidor $CRONOGRAMA_SERVIDOR"
