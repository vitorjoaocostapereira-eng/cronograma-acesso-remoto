#!/usr/bin/env python3
"""Acerta a tradução src/lang/pt_PT.rs do RustDesk para português de Portugal atual.
Chamado por aplicar-marca.sh (na raiz do código do RustDesk)."""
import re, sys
F = "src/lang/pt_PT.rs"
t = open(F, encoding="utf-8").read()

# Traduções inteiras (chave inglesa -> português de Portugal)
EXATAS = {
    "Login": "Iniciar sessão",
    "Auto Login": 'Início de sessão automático (só funciona com \\"Bloquear após o fim da sessão\\" ativado)',
    "Pinch to Zoom": "Afastar os dedos para ampliar",
    "empty_address_book_tip": "De momento não há dispositivos na sua lista de endereços.",
    "Someone turns on privacy mode, exit": "Alguém ativou o modo de privacidade. A sessão vai terminar.",
    "Unsupported": "Não suportado",
    "Disconnected": "Desligado",
    "Tags": "Etiquetas",
    "Original": "Original",
    # Janela principal (aspeto Cronograma, 5/12/2026)
    "Your Desktop": "Este computador",
    "desk_tip": "Para receber assistência, diga o ID e a palavra-passe ao técnico da Cronograma.",
    "Control Remote Desktop": "Ligar a outro computador",
    "Enter Remote ID": "Escreva o ID do outro computador",
    "One-time Password": "Palavra-passe",
}
# Substituições dentro das traduções (ortografia atual e termos de Portugal)
TROCAS = [
    (r"Activ", "Ativ"), (r"activ", "ativ"), (r"ACTIVE", "ATIVE"),
    (r"Selecção", "Seleção"), (r"selecção", "seleção"),
    (r"Optimiz", "Otimiz"), (r"optimiz", "otimiz"),
    (r"reacção", "reação"), (r"Acção", "Ação"), (r"acção", "ação"),
    (r"correctamente", "corretamente"), (r"Directo", "Direto"), (r"directo", "direto"),
    (r"Ecran\b", "Ecrã"), (r"ecran\b", "ecrã"),
    (r"Configurações", "Definições"), (r"configurações", "definições"),
    (r"Desabilitar", "Desativar"), (r"desabilitar", "desativar"),
    (r"Habilitar", "Ativar"), (r"habilitar", "ativar"),
    (r"Desconectad", "Desligad"), (r"desconectad", "desligad"),
    (r"Conectad", "Ligad"), (r"conectad", "ligad"),
    (r"\bvia relay\b", "por retransmissão"), (r"\bum relay\b", "a retransmissão"),
]

def linha(m):
    chave, valor = m.group(1), m.group(2)
    if chave in EXATAS:
        valor = EXATAS[chave]
    else:
        for a, b in TROCAS:
            valor = re.sub(a, b, valor)
    return f'("{chave}", "{valor}"),'

novo, n = re.subn(r'\("((?:[^"\\]|\\.)*)", "((?:[^"\\]|\\.)*)"\),', linha, t)
if n < 500:
    sys.exit(f"ERRO: só encontrei {n} traduções em {F}")
open(F, "w", encoding="utf-8").write(novo)
print(f"ok  {F}: português de Portugal ({n} textos revistos)")
