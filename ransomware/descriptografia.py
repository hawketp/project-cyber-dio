"""Descriptografia de arquivos com Fernet (ransomware simulado, educacional).

Restaura arquivos criptografados ao conteúdo original, usando a chave armazenada
localmente dentro do laboratorio. Todas as operacoes sao restritas ao escopo
permitido.
"""

from __future__ import annotations

from pathlib import Path

from cryptography.fernet import Fernet, InvalidToken

from .criptografia import carregar_chave, _fernet
from .seguranca import (
    ARQUIVOS_TESTE_DIR,
    CHAVE_PATH,
    EXTENSAO_CRIPTOGRAFADO,
    garantir_diretorio_teste,
    esta_criptografado,
    validar_caminho,
)


def descriptografar_arquivo(caminho: Path, chave: bytes) -> Path:
    """Descriptografa um arquivo .criptografado e restaura o nome original.

    Levanta ValueError se o caminho estiver fora do laboratorio, e InvalidToken
    se a chave nao corresponder ao arquivo.
    """
    caminho = validar_caminho(caminho)
    if not caminho.exists():
        raise FileNotFoundError(f"Arquivo nao encontrado: {caminho}")
    if not esta_criptografado(caminho.name):
        raise ValueError(f"Arquivo nao esta criptografado: {caminho.name}")

    fernet = _fernet(chave)
    dados_criptografados = caminho.read_bytes()
    try:
        dados_originais = fernet.decrypt(dados_criptografados)
    except InvalidToken as exc:
        raise InvalidToken(
            f"Chave invalida ou arquivo corrompido: {caminho.name}"
        ) from exc

    # Remove a extensao .criptografado para recuperar o nome original.
    # Ex: teste_01.txt.criptografado -> teste_01.txt
    nome_original = caminho.name[: -len(EXTENSAO_CRIPTOGRAFADO)]
    caminho_saida = caminho.with_name(nome_original)
    validar_caminho(caminho_saida)
    caminho_saida.write_bytes(dados_originais)

    # Remove o arquivo criptografado somente apos gravar com sucesso o original.
    caminho.unlink()
    return caminho_saida


def descriptografar_todos(chave: bytes | None = None) -> list[Path]:
    """Descriptografa todos os arquivos .criptografados do diretorio de teste.

    Se `chave` nao for informado, carrega a chave salva localmente.
    Retorna a lista de arquivos restaurados.
    """
    garantir_diretorio_teste()
    if chave is None:
        chave = carregar_chave()

    criptografados = [
        p for p in ARQUIVOS_TESTE_DIR.iterdir()
        if p.is_file() and esta_criptografado(p.name)
    ]
    restaurados: list[Path] = []
    for arquivo in criptografados:
        try:
            destino = descriptografar_arquivo(arquivo, chave)
            restaurados.append(destino)
        except Exception as exc:  # pragma: no cover - tratamento defensivo
            print(f"[ERRO] Falha ao descriptografar {arquivo.name}: {exc}")
    return restaurados


def verificar_integridade(original: Path, recuperado: Path) -> bool:
    """Compara conteudo de dois arquivos byte a byte. Retorna True se iguais."""
    if not original.exists() or not recuperado.exists():
        return False
    return Path(original).read_bytes() == Path(recuperado).read_bytes()
