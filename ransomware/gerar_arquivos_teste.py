"""Geracao automatica de arquivos ficticios para testes de criptografia.

Cria arquivos de texto dentro de ransomware/arquivos_teste/ somente.
Nunca modifica arquivos externos ao laboratorio.
"""

from __future__ import annotations

from pathlib import Path

from .seguranca import ARQUIVOS_TESTE_DIR, garantir_diretorio_teste

CONTEUDO_EXEMPLO = """Arquivo de teste do laboratorio de ciberseguranca (DIO).
Este e um arquivo ficticio gerado automaticamente para demonstrar
criptografiacao e descriptografiacao com Fernet.
Nao contem dados pessoais nem credenciais reais.
"""


def gerar_arquivos_teste(quantidade: int = 5) -> list[Path]:
    """Gera `quantidade` arquivos de teste .txt no diretorio do laboratorio.

    Retorna a lista de caminhos criados. Nao sobrescreve arquivos existentes
    com o mesmo nome (acrescenta sufixo numerico se necessario).
    """
    garantir_diretorio_teste()
    criados: list[Path] = []
    for i in range(1, quantidade + 1):
        nome = f"teste_{i:02d}.txt"
        caminho = ARQUIVOS_TESTE_DIR / nome
        contador = 1
        while caminho.exists():
            nome = f"teste_{i:02d}_{contador}.txt"
            caminho = ARQUIVOS_TESTE_DIR / nome
            contador += 1
        caminho.write_text(CONTEUDO_EXEMPLO, encoding="utf-8")
        criados.append(caminho)
    return criados


def listar_arquivos_teste() -> list[Path]:
    """Retorna os arquivos .txt nao criptografados do diretorio de teste."""
    from .seguranca import lista_arquivos_validos

    return lista_arquivos_validos()
