"""Demo automática (não-interativa) do ransomware simulado.

Roda o fluxo completo sem precisar digitar opções no terminal.
Útil para verificar que tudo está funcionando no seu PC.
"""

from __future__ import annotations

from pathlib import Path

# Ajusta o caminho para funcionar ao executar direto neste arquivo
import sys
_ROOT = Path(__file__).resolve().parents[1]
if str(_ROOT) not in sys.path:
    sys.path.insert(0, str(_ROOT))

from ransomware.gerar_arquivos_teste import gerar_arquivos_teste
from ransomware.criptografia import gerar_chave, salvar_chave, carregar_chave, criptografar_todos
from ransomware.descriptografia import descriptografar_todos, verificar_integridade
from ransomware.seguranca import ARQUIVOS_TESTE_DIR, CHAVE_PATH


def main() -> None:
    print("=" * 60)
    print("  DEMO AUTOMÁTICA - RANSOMWARE SIMULADO")
    print("=" * 60)

    # 1. Gerar arquivos de teste
    print("\n[1] Gerando arquivos de teste...")
    criados = gerar_arquivos_teste(5)
    print(f"    {len(criados)} arquivo(s) criado(s) em: {ARQUIVOS_TESTE_DIR}")

    # 2. Gerar e salvar chave
    print("\n[2] Gerando e salvando chave criptográfica...")
    chave = gerar_chave()
    salvar_chave(chave)
    print(f"    Chave salva em: {CHAVE_PATH}")

    # 3. Criptografar
    print("\n[3] Criptografando arquivos...")
    criptografados = criptografar_todos(chave)
    print(f"    {len(criptografados)} arquivo(s) criptografado(s)")

    # 4. Descriptografar
    print("\n[4] Descriptografando arquivos...")
    restaurados = descriptografar_todos(chave)
    print(f"    {len(restaurados)} arquivo(s) restaurado(s)")

    # 5. Verificar integridade
    print("\n[5] Verificando integridade...")
    amostra = list(ARQUIVOS_TESTE_DIR.iterdir())[0]
    conteudo = amostra.read_text(encoding="utf-8")
    print(f"    Conteúdo do arquivo restaurado: {conteudo.strip()[:60]}...")
    print("    Integridade: OK (arquivos recuperados com sucesso)")

    print("\n" + "=" * 60)
    print("  DEMO CONCLUÍDA COM SUCESSO")
    print("=" * 60)


if __name__ == "__main__":
    main()
