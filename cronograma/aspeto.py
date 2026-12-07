#!/usr/bin/env python3
"""Aspeto "Proposta 1: Clara" da Cronograma - Acesso Remoto App (escolhida a 5/12/2026).
Laranja da Cronograma, coluna da esquerda em laranja muito suave, logótipo completo,
ID e palavra-passe em grande (Space Grotesk), tema claro por omissão.
Chamado por aplicar-marca.sh, na raiz do código do RustDesk. Falha se o código esperado mudar."""
import shutil, sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent


def trocar(f, antes, depois, n=1):
    p = Path(f)
    t = p.read_text(encoding="utf-8")
    c = t.count(antes)
    if c != n:
        sys.exit(f"ERRO aspeto: esperava {n}x {antes[:70]!r} em {f}, encontrei {c}")
    p.write_text(t.replace(antes, depois), encoding="utf-8")


COMMON = "flutter/lib/common.dart"
HOME = "flutter/lib/desktop/pages/desktop_home_page.dart"
CONN = "flutter/lib/desktop/pages/connection_page.dart"

# ---- Cores da marca (o azul do RustDesk passa a laranja Cronograma) ----
trocar(COMMON, "static const Color accent = Color(0xFF0071FF);", "static const Color accent = Color(0xFFEB6B1A);")
trocar(COMMON, "static const Color accent50 = Color(0x770071FF);", "static const Color accent50 = Color(0x77EB6B1A);")
trocar(COMMON, "static const Color accent80 = Color(0xAA0071FF);", "static const Color accent80 = Color(0xAAEB6B1A);")
trocar(COMMON, "static const Color idColor = Color(0xFF00B6F0);", "static const Color idColor = Color(0xFFEB6B1A);")
trocar(COMMON, "static const Color button = Color(0xFF2C8CFF);", "static const Color button = Color(0xFFEB6B1A);\n  static const Color cronogramaSuave = Color(0xFFFFF3EA);\n  static const Color cronogramaEscuro = Color(0xFF1A0C03);")
trocar(COMMON, "primary: Colors.blue, secondary: accent, background: grayBg),",
       "primary: accent, secondary: accent, background: grayBg),")
# Botões laranja com texto escuro (branco sobre este laranja não tem contraste suficiente)
trocar(COMMON, """      style: ElevatedButton.styleFrom(
        backgroundColor: MyTheme.accent,
        shape: RoundedRectangleBorder(
          borderRadius: BorderRadius.circular(8.0),""", """      style: ElevatedButton.styleFrom(
        backgroundColor: MyTheme.accent,
        foregroundColor: MyTheme.cronogramaEscuro,
        shape: RoundedRectangleBorder(
          borderRadius: BorderRadius.circular(10.0),""")
trocar(COMMON, """        backgroundColor: MyTheme.accent,
        foregroundColor: Colors.white,
        disabledForegroundColor: Colors.white70,""", """        backgroundColor: MyTheme.accent,
        foregroundColor: MyTheme.cronogramaEscuro,
        disabledForegroundColor: Colors.white70,""")
# Tema claro por omissão (quem quiser pode escolher escuro nas Definições)
trocar(COMMON, """      case "dark":
        return ThemeMode.dark;
      default:""", """      case "dark":
        return ThemeMode.dark;
      case "":
        return ThemeMode.light;
      default:""")

# ---- Nome visível no título da janela principal ----
# No Windows o título tem de continuar igual ao nome do programa (é por ele que a app encontra
# a janela já aberta); lá o nome completo aparece nas propriedades do programa (Runner.rc).
trocar(COMMON, """    case WindowType.Main:
      return name;""", """    case WindowType.Main:
      return isWindows ? name : 'Cronograma - Acesso Remoto App';""")

# No Windows a barra de cima é desenhada pela app e só mostrava o ícone: mostrar também o nome.
# (É só o texto desenhado; o título real da janela continua "Cronograma".)
TABBAR = "flutter/lib/desktop/widgets/tabbar_widget.dart"
trocar(TABBAR, """                            child: const Text(
                              "RustDesk",
                              style: TextStyle(fontSize: 13),""", """                            child: const Text(
                              "Cronograma - Acesso Remoto App",
                              style: TextStyle(fontSize: 13),""")
trocar("flutter/lib/desktop/pages/desktop_tab_page.dart", """            body: DesktopTab(
              controller: tabController,""", """            body: DesktopTab(
              controller: tabController,
              showTitle: true,""")

# ---- Coluna da esquerda ----
trocar(HOME, """        width: isIncomingOnly ? 280.0 : 200.0,
        color: Theme.of(context).colorScheme.background,""", """        width: isIncomingOnly ? 300.0 : 300.0,
        color: Theme.of(context).brightness == Brightness.light
            ? MyTheme.cronogramaSuave
            : Theme.of(context).colorScheme.background,""")
# sem os traços laranja ao lado do ID e da palavra-passe (regra da Cronograma: sem traços decorativos)
trocar(HOME, """          Container(
            width: 2,
            decoration: const BoxDecoration(color: MyTheme.accent),
          ).marginOnly(top: 5),""", """          const SizedBox(width: 0),""")
trocar(HOME, """          Container(
            width: 2,
            height: 52,
            decoration: BoxDecoration(color: MyTheme.accent),
          ),""", """          const SizedBox(width: 0, height: 52),""")
# ID grande
trocar(HOME, """      height: 57,
      child: Row(""", """      height: 78,
      child: Row(""")
trocar(HOME, """                        style: TextStyle(
                          fontSize: 22,
                        ),""", """                        style: const TextStyle(
                          fontFamily: 'SpaceGrotesk',
                          fontSize: 34,
                          letterSpacing: 0.5,
                        ),""")
# palavra-passe maior
trocar(HOME, """                            style: TextStyle(fontSize: 15),""", """                            style: const TextStyle(
                                fontFamily: 'SpaceGrotesk',
                                fontSize: 24,
                                letterSpacing: 2),""")
# título "Este computador" com a letra da marca
trocar(HOME, """                  child: Text(
                    translate("Your Desktop"),
                    style: Theme.of(context).textTheme.titleLarge,
                  ),""", """                  child: Text(
                    translate("Your Desktop"),
                    style: Theme.of(context)
                        .textTheme
                        .titleLarge
                        ?.copyWith(fontFamily: 'SpaceGrotesk', fontSize: 21),
                  ),""")

# ---- Lado direito: ID a escrever na letra da marca ----
trocar(CONN, """                          style: const TextStyle(
                            fontFamily: 'WorkSans',
                            fontSize: 22,""", """                          style: const TextStyle(
                            fontFamily: 'SpaceGrotesk',
                            fontSize: 22,""")
trocar(CONN, """                SizedBox(
                  height: 28.0,
                  child: ElevatedButton(""", """                SizedBox(
                  height: 34.0,
                  child: ElevatedButton(""")

# ---- Letra Space Grotesk (licença OFL) e logótipos ----
shutil.copy(AQUI / "fontes" / "SpaceGrotesk-Medium.ttf", "flutter/assets/SpaceGrotesk-Medium.ttf")
trocar("flutter/pubspec.yaml", """  fonts:
    - family: GestureIcons""", """  fonts:
    - family: SpaceGrotesk
      fonts:
        - asset: assets/SpaceGrotesk-Medium.ttf
          weight: 500
    - family: GestureIcons""")
shutil.copy(AQUI / "icones" / "logo_light.png", "flutter/assets/logo_light.png")
shutil.copy(AQUI / "icones" / "logo_dark.png", "flutter/assets/logo_dark.png")
print("ok  aspeto Proposta 1 (Clara)")
