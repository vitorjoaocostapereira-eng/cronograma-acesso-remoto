#!/usr/bin/env python3
"""Corrige a instalação Windows quando o programa tem outro nome (Cronograma).
O RustDesk copia rustdesk.exe para a pasta mas os atalhos e o arranque usam Cronograma.exe;
a atualização (update_me) já muda o nome com rename_exe_cmd, a instalação (install_me) não."""
import sys
F = "src/platform/windows.rs"
t = open(F, encoding="utf-8").read()
a1 = 'md \\"{path}\\"\n{copy_exe}\nreg add {subkey} /f\n'
b1 = 'md \\"{path}\\"\n{copy_exe}\n{rename_exe}\nreg add {subkey} /f\n'
a2 = '        copy_exe = copy_exe_cmd(&src_exe, &exe, &path)?,\n        import_config = get_import_config(&exe),\n'
b2 = '        copy_exe = copy_exe_cmd(&src_exe, &exe, &path)?,\n        rename_exe = rename_exe_cmd(&src_exe, &path)?,\n        import_config = get_import_config(&exe),\n'
for a, b in ((a1, b1), (a2, b2)):
    if t.count(a) != 1:
        sys.exit(f"ERRO: não encontrei (uma vez) o texto esperado em {F}: {a[:40]!r}")
    t = t.replace(a, b)
open(F, "w", encoding="utf-8").write(t)
print(f"ok  {F}: a instalação passa a criar Cronograma.exe")
