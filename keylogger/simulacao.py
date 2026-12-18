"""Simulacao educacional de keylogger controlado (Tkinter).

Captura APENAS o que o usuario digita voluntariamente dentro da janela
de teste. Nenhuma captura global, oculta, persistente ou de credenciais.
"""

from __future__ import annotations

from pathlib import Path
import tkinter as tk
from tkinter import messagebox, scrolledtext

try:
    from .registro import (
        garantir_diretorio_logs,
        registrar_entrada,
        ler_registros,
        limpar_registros,
        ARQUIVO_LOG,
    )
except ImportError:  # execucao direta como script: ajusta o caminho do pacote
    import sys

    _ROOT = Path(__file__).resolve().parents[1]
    if str(_ROOT) not in sys.path:
        sys.path.insert(0, str(_ROOT))
    from keylogger.registro import (
        garantir_diretorio_logs,
        registrar_entrada,
        ler_registros,
        limpar_registros,
        ARQUIVO_LOG,
    )


class KeyloggerSimulado:
    """Logica de captura restrita a uma janela de teste local."""

    def __init__(self, arquivo_log: Path = ARQUIVO_LOG):
        self.arquivo_log = Path(arquivo_log)
        self.ativo = False
        self.entradas: list[str] = []

    def autorizar(self) -> bool:
        """Solicita autorizacao explicita do usuario antes de iniciar."""
        return messagebox.askyesno(
            "Autorizacao - Keylogger Educacional",
            "Esta janela vai registrar so o que voce digitar aqui dentro.\n"
            "Nao ha captura global de teclado nem envio de dados.\n\n"
            "Deseja autorizar o inicio da captura?",
        )

    def iniciar(self) -> None:
        self.ativo = True
        self.entradas = []
        garantir_diretorio_logs()

    def finalizar(self) -> str:
        """Encerra a captura e retorna os registros acumulados."""
        self.ativo = False
        return ler_registros(self.arquivo_log)

    def registrar_tecla(self, caractere: str) -> None:
        """Registra uma tecla digitada apenas se a captura estiver ativa."""
        if not self.ativo:
            return
        self.entradas.append(caractere)
        registrar_entrada(caractere, self.arquivo_log)


def build_app() -> tk.Tk:
    """Construi a janela de teste do keylogger educacional."""
    sim = KeyloggerSimulado()

    root = tk.Tk()
    root.title("Keylogger Educacional - Simulacao Controlada")
    root.geometry("620x460")

    # Area de instrucao / status
    lbl_status = tk.Label(
        root,
        text="Status: aguardando autorizacao.",
        anchor="w",
        fg="#555",
    )
    lbl_status.pack(fill="x", padx=10, pady=(10, 0))

    # Campo de texto (somente aqui e capturado)
    txt_area = scrolledtext.ScrolledText(root, width=70, height=12, wrap=tk.WORD)
    txt_area.pack(padx=10, pady=10, fill="both", expand=True)
    txt_area.insert(
        tk.END,
        "Digite algo neste campo para ser registrado (somente apos autorizar e iniciar).\n",
    )
    txt_area.config(state=tk.DISABLED)

    # Area de status de registros
    lbl_registros = tk.Label(root, text="Registros: nenhum ainda.", anchor="w", fg="#555")
    lbl_registros.pack(fill="x", padx=10, pady=(0, 5))

    def atualizar_status(msg: str, cor: str = "#555") -> None:
        lbl_status.config(text=msg, fg=cor)

    def atualizar_contador() -> None:
        conteudo = ler_registros(sim.arquivo_log)
        n_linhas = len([l for l in conteudo.splitlines() if l.strip()])
        lbl_registros.config(text=f"Registros: {n_linhas} entrada(oes) em {sim.arquivo_log.name}")

    def on_autorizar_iniciar() -> None:
        if not sim.autorizar():
            atualizar_status("Autorizacao negada. Captura nao iniciada.", "#b00020")
            return
        sim.iniciar()
        txt_area.config(state=tk.NORMAL)
        txt_area.focus_set()
        atualizar_status("Captura ATIVA. So o que voce digitar aqui sera registrado.", "#006400")
        atualizar_contador()
        messagebox.showinfo(
            "Captura iniciada",
            "Agora digite no campo de texto. Apenas este conteudo sera registrado.",
        )

    def on_finalizar() -> None:
        sim.finalizar()
        txt_area.config(state=tk.DISABLED)
        atualizar_status("Captura ENCERRADA pelo usuario.", "#b00020")
        atualizar_contador()
        # Apresenta registros no terminal (saida padrão)
        print("\n=== REGISTROS DO KEYLOGGER EDUCACIONAL ===")
        print(ler_registros(sim.arquivo_log) or "(vazio)")
        print("=========================================\n")
        messagebox.showinfo(
            "Captura encerrada",
            f"Registros salvos em {sim.arquivo_log}. Veja o terminal para o conteúdo completo.",
        )

    def on_visualizar() -> None:
        conteudo = ler_registros(sim.arquivo_log)
        janela = tk.Toplevel(root)
        janela.title("Visualizar Registros")
        janela.geometry("520x340")
        area = scrolledtext.ScrolledText(janela, width=60, height=18, wrap=tk.WORD)
        area.pack(padx=10, pady=10, fill="both", expand=True)
        area.insert(tk.END, conteudo or "Nenhum registro encontrado.")
        area.config(state=tk.DISABLED)
        tk.Button(janela, text="Fechar", command=janela.destroy).pack(pady=(0, 10))

    def on_tecla(event) -> None:
        # Registra somente enquanto ativo e somente caracteres digitados neste widget.
        if sim.ativo and event.char:
            sim.registrar_tecla(event.char)
            atualizar_contador()
        return None

    txt_area.bind("<Key>", on_tecla)

    # Botoes
    frame_botoes = tk.Frame(root)
    frame_botoes.pack(pady=10)

    btn_iniciar = tk.Button(
        frame_botoes,
        text="Autorizar e Iniciar",
        bg="#006400",
        fg="white",
        width=20,
        command=on_autorizar_iniciar,
    )
    btn_iniciar.pack(side="left", padx=6)

    btn_finalizar = tk.Button(
        frame_botoes,
        text="Finalizar Captura",
        bg="#b00020",
        fg="white",
        width=20,
        command=on_finalizar,
    )
    btn_finalizar.pack(side="left", padx=6)

    btn_ver = tk.Button(
        frame_botoes,
        text="Visualizar Registros",
        width=20,
        command=on_visualizar,
    )
    btn_ver.pack(side="left", padx=6)

    btn_sair = tk.Button(
        frame_botoes,
        text="Sair",
        width=12,
        command=root.destroy,
    )
    btn_sair.pack(side="left", padx=6)

    atualizar_contador()
    return root


def main() -> None:
    try:
        app = build_app()
        app.mainloop()
    except Exception as exc:  # pragma: no cover - exibicao de erro na GUI
        print(f"[ERRO] Falha ao executar o keylogger simulado: {exc}")
        raise


if __name__ == "__main__":
    main()
