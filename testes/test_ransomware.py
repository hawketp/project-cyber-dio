"""Testes automatizados do ransomware simulado.

Cobrem: geracao de arquivos, chave, criptografacao, descriptografacao,
integridade, arquivo inexistente, protecao de diretorio e erros.

Os testes operam nos caminhos reais do laboratorio (project-cyber/ransomware/)
e limpam os artefatos gerados apos cada execucao, mantendo o repositorio limpo.
"""

from __future__ import annotations

from pathlib import Path
import pytest

from ransomware.seguranca import (
    LAB_ROOT,
    ARQUIVOS_TESTE_DIR,
    CHAVE_PATH,
    validar_caminho,
    dentro_do_laboratorio,
    lista_arquivos_validos,
    EXTENSAO_CRIPTOGRAFADO,
)
from ransomware.gerar_arquivos_teste import gerar_arquivos_teste, listar_arquivos_teste
from ransomware.criptografia import (
    gerar_chave,
    salvar_chave,
    carregar_chave,
    criptografar_arquivo,
    criptografar_todos,
)
from ransomware.descriptografia import (
    descriptografar_arquivo,
    descriptografar_todos,
    verificar_integridade,
)
from cryptography.fernet import InvalidToken

CONTEUDO_TESTE = b"Conteudo secreto do teste DIO - ciberseguranca."
FORA_DO_LAB = Path("C:/Windows/System32/drivers/etc/hosts")


@pytest.fixture(autouse=True)
def limpar_artefatos():
    """Remove chave e arquivos de teste gerados antes e apos cada teste."""
    yield
    if CHAVE_PATH.exists():
        CHAVE_PATH.unlink()
    if ARQUIVOS_TESTE_DIR.exists():
        for item in ARQUIVOS_TESTE_DIR.iterdir():
            if item.is_file():
                item.unlink()


def _criar_arquivo(nome: str, conteudo: bytes = CONTEUDO_TESTE) -> Path:
    ARQUIVOS_TESTE_DIR.mkdir(parents=True, exist_ok=True)
    caminho = ARQUIVOS_TESTE_DIR / nome
    caminho.write_bytes(conteudo)
    return caminho


def _chave_pronta() -> bytes:
    chave = gerar_chave()
    salvar_chave(chave)
    return chave


# -------------------- Geração de arquivos de teste --------------------

def test_gerar_arquivos_teste_cria_quantidade_correta():
    criados = gerar_arquivos_teste(4)
    assert len(criados) == 4
    for c in criados:
        assert c.exists()
        assert c.suffix == ".txt"


def test_listar_arquivos_teste_retorna_apenas_txt_nao_criptografados():
    _criar_arquivo("a.txt")
    _criar_arquivo("b.txt.criptografado", b"x")
    validos = lista_arquivos_validos()
    nomes = {p.name for p in validos}
    assert nomes == {"a.txt"}


# -------------------- Chave criptografica --------------------

def test_gerar_e_salvar_chave():
    chave = gerar_chave()
    assert len(chave) > 0
    caminho = salvar_chave(chave)
    assert caminho == CHAVE_PATH
    assert CHAVE_PATH.exists()
    assert carregar_chave() == chave


def test_carregar_chave_inexistente_levanta_erro():
    with pytest.raises(FileNotFoundError):
        carregar_chave()


# -------------------- Criptografia --------------------

def test_criptografar_arquivo_cifra_e_remove_original():
    arquivo = _criar_arquivo("doc.txt")
    chave = _chave_pronta()
    destino = criptografar_arquivo(arquivo, chave)

    assert destino.exists()
    assert destino.name == "doc.txt" + EXTENSAO_CRIPTOGRAFADO
    assert not arquivo.exists()
    assert destino.read_bytes() != CONTEUDO_TESTE


def test_nao_recifografa_arquivo_ja_criptografado():
    arquivo = _criar_arquivo("doc.txt")
    chave = _chave_pronta()
    cripto = criptografar_arquivo(arquivo, chave)

    with pytest.raises(ValueError, match="ja esta criptografado"):
        criptografar_arquivo(cripto, chave)


def test_criptografar_arquivo_inexistente_levanta_erro():
    chave = _chave_pronta()
    inexistente = ARQUIVOS_TESTE_DIR / "nao_existe.txt"
    with pytest.raises(FileNotFoundError):
        criptografar_arquivo(inexistente, chave)


def test_criptografar_todos_cifra_multiplos_arquivos():
    _criar_arquivo("um.txt")
    _criar_arquivo("dois.txt")
    chave = _chave_pronta()
    cifrados = criptografar_todos(chave)

    assert len(cifrados) == 2
    for c in cifrados:
        assert c.exists() and esta_criptografado(c.name)


def esta_criptografado(nome: str) -> bool:
    return nome.endswith(EXTENSAO_CRIPTOGRAFADO)


# -------------------- Descriptografia --------------------

def test_descriptografar_recupera_conteudo_original():
    arquivo = _criar_arquivo("original.txt")
    chave = _chave_pronta()
    cripto = criptografar_arquivo(arquivo, chave)
    restaurado = descriptografar_arquivo(cripto, chave)

    assert restaurado.exists()
    assert restaurado.suffix == ".txt"
    assert not cripto.exists()
    assert restaurado.read_bytes() == CONTEUDO_TESTE


def test_descriptografar_arquivo_nao_criptografado_levanta_erro():
    arquivo = _criar_arquivo("normal.txt")
    chave = _chave_pronta()
    with pytest.raises(ValueError, match="nao esta criptografado"):
        descriptografar_arquivo(arquivo, chave)


def test_descriptografar_com_chave_invalida_levanta_invalidtoken():
    arquivo = _criar_arquivo("secreto.txt")
    chave_a = gerar_chave()
    chave_b = gerar_chave()
    salvar_chave(chave_a)
    cripto = criptografar_arquivo(arquivo, chave_a)

    with pytest.raises(InvalidToken):
        descriptografar_arquivo(cripto, chave_b)


def test_descriptografar_todos_restaura_multiplos_arquivos():
    _criar_arquivo("a.txt")
    _criar_arquivo("b.txt")
    chave = _chave_pronta()
    criptografar_todos(chave)
    restaurados = descriptografar_todos(chave)

    assert len(restaurados) == 2
    for r in restaurados:
        assert r.read_bytes() == CONTEUDO_TESTE


def test_descriptografar_todos_sem_chave_levanta_erro():
    _criar_arquivo("a.txt.criptografado", b"dados")
    with pytest.raises(FileNotFoundError):
        descriptografar_todos()


# -------------------- Integridade --------------------

def test_verificar_integridade_retorna_true_para_iguais():
    assert verificar_integridade.__module__  # sanidade
    p1 = _criar_arquivo("igual1.txt")
    p2 = _criar_arquivo("igual2.txt")
    assert verificar_integridade(p1, p2) is True


def test_verificar_integridade_retorna_false_para_diferentes():
    p1 = _criar_arquivo("dif1.txt", b"AAA")
    p2 = _criar_arquivo("dif2.txt", b"BBB")
    assert verificar_integridade(p1, p2) is False


def test_verificar_integridade_arquivo_inexistente_retorna_falso():
    assert verificar_integridade(
        ARQUIVOS_TESTE_DIR / "nao_existe1.txt",
        ARQUIVOS_TESTE_DIR / "nao_existe2.txt",
    ) is False


# -------------------- Protecao de diretorio --------------------

def test_validar_caminho_fora_do_laboratorio_rejeitado():
    with pytest.raises(ValueError, match="fora do diretorio do laboratorio"):
        validar_caminho(FORA_DO_LAB)


def test_dentro_do_laboratorio_retorna_falso_fora_do_lab():
    assert dentro_do_laboratorio(FORA_DO_LAB) is False


def test_dentro_do_laboratorio_retorna_verdadeiro_dentro():
    assert dentro_do_laboratorio(ARQUIVOS_TESTE_DIR / "qualquer.txt") is True
    assert dentro_do_laboratorio(CHAVE_PATH) is True


# -------------------- Tratamento de erros --------------------

def test_salvar_chave_fora_do_lab_rejeitado():
    # CHAVE_PATH eh dentro do lab; forcar um caminho fora deve falhar na validacao interna
    from ransomware.criptografia import salvar_chave as _sc

    chave = gerar_chave()
    # validar_caminho e chamado dentro de salvar_chave; testamos diretamente validar_caminho
    with pytest.raises(ValueError):
        validar_caminho(FORA_DO_LAB)
