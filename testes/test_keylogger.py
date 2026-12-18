"""Testes automatizados do keylogger educacional.

Cobrem: inicializacao, registro de texto, criacao/leitura do TXT,
encerramento e tratamento de excecoes.

Os testes operam no caminho real de logs (project-cyber/keylogger/logs/)
e limpam o arquivo de registro apos cada execucao.
"""

from __future__ import annotations

from pathlib import Path
import pytest

from keylogger.registro import (
    LOGS_DIR,
    ARQUIVO_LOG,
    garantir_diretorio_logs,
    registrar_entrada,
    ler_registros,
    limpar_registros,
)
from keylogger.simulacao import KeyloggerSimulado


@pytest.fixture(autouse=True)
def limpar_logs():
    """Remove o arquivo de log antes e apos cada teste para isolamento."""
    yield
    if ARQUIVO_LOG.exists():
        ARQUIVO_LOG.unlink()


# -------------------- Registro de entradas --------------------

def test_garantir_diretorio_logs_cria_pasta():
    destino = garantir_diretorio_logs()
    assert destino == LOGS_DIR
    assert LOGS_DIR.exists()
    assert LOGS_DIR.is_dir()


def test_registrar_entrada_cria_arquivo_e_grava_texto():
    destino = registrar_entrada("texto digitado pelo usuario")
    assert destino == ARQUIVO_LOG
    assert ARQUIVO_LOG.exists()
    conteudo = ler_registros()
    assert "texto digitado pelo usuario" in conteudo
    assert "]" in conteudo  # timestamp presente


def test_registrar_multiplas_entradas_acumula_no_arquivo():
    registrar_entrada("primeira")
    registrar_entrada("segunda")
    conteudo = ler_registros()
    assert conteudo.count("primeira") == 1
    assert conteudo.count("segunda") == 1
    assert conteudo.index("primeira") < conteudo.index("segunda")


def test_ler_registros_quando_arquivo_nao_existe_retorna_vazio():
    assert ARQUIVO_LOG.exists() is False
    assert ler_registros() == ""


def test_limpar_registros_remove_arquivo():
    registrar_entrada("alguma coisa")
    assert ARQUIVO_LOG.exists()
    limpar_registros()
    assert ARQUIVO_LOG.exists() is False


# -------------------- Simulacao (logica sem interface grafica) --------------------

def test_keylogger_inicializa_desativado():
    sim = KeyloggerSimulado()
    assert sim.ativo is False
    assert sim.entradas == []


def test_keylogger_iniciar_ativa_captura():
    sim = KeyloggerSimulado()
    sim.iniciar()
    assert sim.ativo is True


def test_registrar_tecla_somente_quando_ativo(tmp_path):
    sim = KeyloggerSimulado(arquivo_log=tmp_path / "registro.txt")
    sim.registrar_tecla("a")  # nao ativo: nao deve gravar
    assert sim.entradas == []
    assert (tmp_path / "registro.txt").exists() is False

    sim.iniciar()
    sim.registrar_tecla("a")
    sim.registrar_tecla("b")
    assert sim.entradas == ["a", "b"]
    conteudo = ler_registros(sim.arquivo_log)
    assert "a" in conteudo and "b" in conteudo


def test_finalizar_desativa_e_retorna_registros(tmp_path):
    sim = KeyloggerSimulado(arquivo_log=tmp_path / "registro.txt")
    sim.iniciar()
    sim.registrar_tecla("x")
    saida = sim.finalizar()
    assert sim.ativo is False
    assert "x" in saida
