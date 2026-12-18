"""Protecao de diretorio do laboratorio de ciberseguranca.

Este modulo garante que todas as operacoes de criptografia/descriptografiacao
sejam restritas ao diretorio do laboratorio, impedindo acesso a arquivos
fora do escopo permitido. Nao e permitido ler, gravar ou modificar qualquer
arquivo fora de project-cyber/ransomware/arquivos_teste/ (e o arquivo de chave
local em ransomware/).
"""

from __future__ import annotations

from pathlib import Path

# Raiz do laboratorio (project-cyber/). __file__ = .../ransomware/seguranca.py
LAB_ROOT: Path = Path(__file__).resolve().parents[1]

# Diretorio onde ficam os arquivos de teste (o unico local onde se escreve/le dados).
ARQUIVOS_TESTE_DIR: Path = LAB_ROOT / "ransomware" / "arquivos_teste"

# Caminho da chave criptografica (armazenada localmente, dentro do laboratorio).
CHAVE_PATH: Path = LAB_ROOT / "ransomware" / "chave.secret"

# Extensao usada para marcar arquivos ja criptografados.
EXTENSAO_CRIPTOGRAFADO: str = ".criptografado"


def dentro_do_laboratorio(caminho: Path | str) -> bool:
    """Retorna True se o caminho (resolvido) estiver dentro da raiz do laboratorio."""
    alvo = Path(caminho).resolve()
    try:
        alvo.relative_to(LAB_ROOT.resolve())
        return True
    except ValueError:
        return False


def validar_caminho(caminho: Path | str) -> Path:
    """Valida que o caminho esta dentro do laboratorio e retorna o caminho resolvido.

    Levanta ValueError se o caminho estiver fora do diretorio permitido.
    """
    alvo = Path(caminho).resolve()
    if not dentro_do_laboratorio(alvo):
        raise ValueError(
            "Acesso negado: caminho fora do diretorio do laboratorio. "
            f"Caminho solicitado: {alvo} | Laboratorio: {LAB_ROOT}"
        )
    return alvo


def garantir_diretorio_teste() -> Path:
    """Garante que o diretorio de arquivos de teste existe e retorna seu caminho."""
    ARQUIVOS_TESTE_DIR.mkdir(parents=True, exist_ok=True)
    return ARQUIVOS_TESTE_DIR


def esta_criptografado(nome_arquivo: str) -> bool:
    """Indica se um arquivo ja foi criptografado (pela extensao)."""
    return nome_arquivo.endswith(EXTENSAO_CRIPTOGRAFADO)


def lista_arquivos_validos() -> list[Path]:
    """Lista arquivos candidatos a criptografar dentro do diretorio de teste.

    Ignora arquivos ja criptografados e o proprio arquivo de chave.
    """
    garantir_diretorio_teste()
    return [
        p
        for p in ARQUIVOS_TESTE_DIR.iterdir()
        if p.is_file() and not esta_criptografado(p.name)
    ]
