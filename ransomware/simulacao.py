"""Interface de terminal do ransomware simulado.

Menu simples e intuitivo que guia o usuario pelo fluxo:
1 gerar arquivos de teste -> 2 gerar/salvar chave -> 3 criptografar ->
4 descriptografar -> 5 verificar integridade -> 6 sair.

Todas as operacoes sao restritas ao diretorio do laboratorio.
"""

from __future__ import annotations

from pathlib import Path

try:
    from .gerar_arquivos_teste import gerar_arquivos_teste, listar_arquivos_teste
    from .criptografia import (
        gerar_chave,
        salvar_chave,
        carregar_chave,
        criptografar_todos,
        criptografar_arquivo,
    )
    from .descriptografia import (
        descriptografar_arquivo,
        descriptografar_todos,
        verificar_integridade,
    )
    from .seguranca import ARQUIVOS_TESTE_DIR, CHAVE_PATH, esta_criptografado
except ImportError:  # execucao direta como script: ajusta o caminho do pacote
    import sys

    _ROOT = Path(__file__).resolve().parents[1]
    if str(_ROOT) not in sys.path:
        sys.path.insert(0, str(_ROOT))
    from ransomware.gerar_arquivos_teste import gerar_arquivos_teste, listar_arquivos_teste
    from ransomware.criptografia import (
        gerar_chave,
        salvar_chave,
        carregar_chave,
        criptografar_todos,
        criptografar_arquivo,
    )
    from ransomware.descriptografia import (
        descriptografar_arquivo,
        descriptografar_todos,
        verificar_integridade,
    )
    from ransomware.seguranca import ARQUIVOS_TESTE_DIR, CHAVE_PATH, esta_criptografado


LINHA = "=" * 60


def exibir_cabecalho() -> None:
    print(LINHA)
    print("  LABORATORIO DE CIBERSEGURANCA - RANSOMWARE SIMULADO")
    print("  Ambiente educacional e controlado - apenas dentro do laboratorio")
    print(LINHA)


def menu() -> None:
    while True:
        exibir_cabecalho()
        print("1. Gerar arquivos de teste")
        print("2. Gerar e salvar chave criptografica")
        print("3. Criptografar arquivos de teste")
        print("4. Descriptografar arquivos de teste")
        print("5. Verificar integridade dos arquivos restaurados")
        print("6. Listar arquivos de teste atuais")
        print("0. Sair")
        print(LINHA)
        opcao = input("Escolha uma opcao: ").strip()

        if opcao == "1":
            opcao_gerar_arquivos()
        elif opcao == "2":
            opcao_gerar_chave()
        elif opcao == "3":
            opcao_criptografar()
        elif opcao == "4":
            opcao_descriptografar()
        elif opcao == "5":
            opcao_verificar_integridade()
        elif opcao == "6":
            opcao_listar()
        elif opcao == "0":
            print("Encerrando o simulador. Ate a próxima!")
            break
        else:
            print("Opcao invalida. Tente novamente.")
        input("\nPressione ENTER para continuar...")


def opcao_gerar_arquivos() -> None:
    try:
        qtd = input("Quantidade de arquivos de teste (padrao 5): ").strip()
        quantidade = int(qtd) if qtd else 5
        if quantidade <= 0:
            print("Quantidade deve ser maior que zero.")
            return
        criados = gerar_arquivos_teste(quantidade)
        print(f"{len(criados)} arquivo(s) de teste criado(s) em:")
        for c in criados:
            print(f"  - {c}")
    except ValueError as exc:
        print(f"[ERRO] Valor invalido: {exc}")
    except Exception as exc:  # pragma: no cover
        print(f"[ERRO] Falha ao gerar arquivos: {exc}")


def opcao_gerar_chave() -> None:
    try:
        if CHAVE_PATH.exists():
            sobrescrever = input(
                "Uma chave ja existe. Deseja sobrescrever? (s/N): "
            ).strip().lower()
            if sobrescrever != "s":
                print("Operacao cancelada. Chave mantida.")
                return
        chave = gerar_chave()
        salvar_chave(chave)
        print(f"Chave gerada e salva com sucesso em: {CHAVE_PATH}")
        print("A chave permanece localmente. Nao e transmitida pela internet.")
    except Exception as exc:  # pragma: no cover
        print(f"[ERRO] Falha ao gerar/salvar chave: {exc}")


def opcao_criptografar() -> None:
    try:
        if not CHAVE_PATH.exists():
            print("Nenhuma chave encontrada. Gere a chave primeiro (opcao 2).")
            return
        alvos = listar_arquivos_teste()
        if not alvos:
            print("Nenhum arquivo de teste disponivel para criptografar.")
            print("Gere arquivos primeiro (opcao 1).")
            return
        print(f"Arquivos a serem criptografados: {len(alvos)}")
        confirmar = input("Confirma criptografacao? (s/N): ").strip().lower()
        if confirmar != "s":
            print("Operacao cancelada.")
            return
        chave = carregar_chave()
        criptografados = criptografar_todos(chave)
        print(f"{len(criptografados)} arquivo(s) criptografado(s) com sucesso.")
        for c in criptografados:
            print(f"  - {c.name}")
    except Exception as exc:  # pragma: no cover
        print(f"[ERRO] Falha na criptografacao: {exc}")


def opcao_descriptografar() -> None:
    try:
        if not CHAVE_PATH.exists():
            print("Nenhuma chave encontrada. Gere a chave primeiro (opcao 2).")
            return
        ARQUIVOS_TESTE_DIR.mkdir(parents=True, exist_ok=True)
        criptografados = [
            p for p in ARQUIVOS_TESTE_DIR.iterdir()
            if p.is_file() and esta_criptografado(p.name)
        ]
        if not criptografados:
            print("Nenhum arquivo criptografado para restaurar.")
            return
        print(f"Arquivos a serem descriptografados: {len(criptografados)}")
        confirmar = input("Confirma descriptografacao? (s/N): ").strip().lower()
        if confirmar != "s":
            print("Operacao cancelada.")
            return
        chave = carregar_chave()
        restaurados = descriptografar_todos(chave)
        print(f"{len(restaurados)} arquivo(s) restaurado(s) com sucesso.")
        for c in restaurados:
            print(f"  - {c.name}")
    except Exception as exc:  # pragma: no cover
        print(f"[ERRO] Falha na descriptografacao: {exc}")


def opcao_verificar_integridade() -> None:
    """Verifica integridade: criptografa uma amostra, descriptografa e compara conteudo."""
    try:
        if not CHAVE_PATH.exists():
            print("Nenhuma chave encontrada. Gere a chave primeiro (opcao 2).")
            return
        alvos = listar_arquivos_teste()
        if not alvos:
            print("Nenhum arquivo de teste disponivel para verificar.")
            return
        chave = carregar_chave()
        amostra = alvos[0]
        conteudo_antes = amostra.read_bytes()

        cripto = criptografar_arquivo(amostra, chave)
        restaurado = descriptografar_arquivo(cripto, chave)
        conteudo_depois = restaurado.read_bytes()

        iguais = conteudo_antes == conteudo_depois
        print(f"Arquivo amostra: {amostra.name}")
        print(f"Conteudo original recuperado com integridade: {'SIM' if iguais else 'NAO'}")
        if not iguais:
            print("[AVISO] O conteudo recuperado difere do original!")
    except Exception as exc:  # pragma: no cover
        print(f"[ERRO] Falha ao verificar integridade: {exc}")


def opcao_listar() -> None:
    try:
        arquivos = list(ARQUIVOS_TESTE_DIR.iterdir()) if ARQUIVOS_TESTE_DIR.exists() else []
        if not arquivos:
            print("Diretorio de arquivos de teste vazio ou nao existe.")
            return
        print(f"Arquivos em {ARQUIVOS_TESTE_DIR}:")
        for a in sorted(arquivos):
            marca = " [criptografado]" if esta_criptografado(a.name) else ""
            print(f"  - {a.name}{marca}")
    except Exception as exc:  # pragma: no cover
        print(f"[ERRO] Falha ao listar arquivos: {exc}")


if __name__ == "__main__":
    try:
        menu()
    except (EOFError, KeyboardInterrupt):
        print("\nEntrada não disponível ou encerrado pelo usuário.")
    except Exception as exc:  # pragma: no cover - evita fechar sozinho em duplo clique
        print(f"\n[ERRO INESPERADO] {exc}")
    finally:
        try:
            input("\nPressione ENTER para sair...")
        except (EOFError, KeyboardInterrupt):
            pass
