"""Garante que a raiz do projeto esteja no sys.path para importes dos pacotes
ransomware/ e keylogger/ ao executar pytest a partir de qualquer diretorio."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
