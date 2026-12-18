"""Gerenciamento de registros (logs) do keylogger educacional.

Escreve e le apenas o que o usuario digitou dentro da janela de teste,
dentro de keylogger/logs/. Nenhuma captura global de teclado.
"""

from __future__ import annotations

from datetime import datetime
from pathlib import Path

LOGS_DIR: Path = Path(__file__).resolve().parent / "logs"
ARQUIVO_LOG: Path = LOGS_DIR / "registro.txt"


def garantir_diretorio_logs() -> Path:
    """Garante que o diretorio de logs existe."""
    LOGS_DIR.mkdir(parents=True, exist_ok=True)
    return LOGS_DIR


def registrar_entrada(texto: str, arquivo: Path | None = None) -> Path:
    """Registra uma entrada de texto com timestamp no arquivo de log.

    Apenas o texto fornecido e gravado (o que o usuario digitou na
    interface). Nao captura nada automaticamente do sistema.
    """
    destino = Path(arquivo) if arquivo else ARQUIVO_LOG
    garantir_diretorio_logs()
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    linha = f"[{timestamp}] {texto}\n"
    with destino.open("a", encoding="utf-8") as f:
        f.write(linha)
    return destino


def ler_registros(arquivo: Path | None = None) -> str:
    """Le o conteúdo completo do arquivo de log. Retorna string vazia se nao existir."""
    destino = Path(arquivo) if arquivo else ARQUIVO_LOG
    if not destino.exists():
        return ""
    return destino.read_text(encoding="utf-8")


def limpar_registros(arquivo: Path | None = None) -> None:
    """Remove o arquivo de log (usado para reiniciar o registro)."""
    destino = Path(arquivo) if arquivo else ARQUIVO_LOG
    if destino.exists():
        destino.unlink()
