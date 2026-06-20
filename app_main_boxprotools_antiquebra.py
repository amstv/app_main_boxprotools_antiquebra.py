from __future__ import annotations

import tkinter as tk
from tkinter import ttk
from pathlib import Path

try:
    import customtkinter as ctk
except Exception:
    ctk = None

from modules import masterizacao, video, audio, imagem, meta, documentos, editor

TITLE = "Módulos do projeto"
BASEDIR = Path(__file__).resolve().parent

PALETTE = {
    "bg": "#0b1015",
    "panel": "#141b22",
    "panel2": "#1b2430",
    "panel3": "#263444",
    "panel4": "#0f1720",
    "panel5": "#101922",
    "text": "#eef4f8",
    "muted": "#9dacba",
    "soft": "#728598",
    "accent": "#31c48d",
    "accent2": "#18b7a3",
    "line": "#32414f",
    "selected": "#284939",
    "white": "#fbfdff",
    "ink": "#071018",
}


class BoxProToolsApp:
    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title("BoxPro Tools")
        self.root.geometry("1500x920")
        self.root.minsize(1280, 820)
        self.configure_basic_styles()
        self.build_ui()

    def configure_basic_styles(self) -> None:
        if ctk:
            try:
                ctk.set_appearance_mode("dark")
            except Exception:
                pass
        style = ttk.Style()
        try:
            style.theme_use("clam")
        except Exception:
            pass
        self.root.configure(bg=PALETTE["bg"])
        style.configure("TNotebook", background=PALETTE["bg"], borderwidth=0)
        style.configure("TNotebook.Tab", background=PALETTE["panel"], foreground=PALETTE["text"], padding=(14, 8), borderwidth=0)
        style.map("TNotebook.Tab", background=[("selected", PALETTE["panel3"])], foreground=[("selected", PALETTE["text"])])
        style.configure("TFrame", background=PALETTE["bg"])
        style.configure("Section.TFrame", background=PALETTE["panel"])
        style.configure("Title.TLabel", background=PALETTE["bg"], foreground=PALETTE["text"], font=("Segoe UI", 14, "bold"))
        style.configure("Subtitle.TLabel", background=PALETTE["bg"], foreground=PALETTE["muted"], font=("Segoe UI", 10))
        style.configure("Header.TLabel", background=PALETTE["panel"], foreground=PALETTE["text"], font=("Segoe UI", 11, "bold"))
        style.configure("Soft.TLabelframe", background=PALETTE["panel"], foreground=PALETTE["text"])
        style.configure("Soft.TLabelframe.Label", background=PALETTE["panel"], foreground=PALETTE["text"])
        style.configure("Primary.TButton", background=PALETTE["panel3"], foreground=PALETTE["text"], padding=(10, 5))
        style.map("Primary.TButton", background=[("active", "#334556")])
        style.configure("Treeview", background=PALETTE["panel"], fieldbackground=PALETTE["panel"], foreground=PALETTE["text"], rowheight=28)
        style.map("Treeview", background=[("selected", PALETTE["selected"])])
        style.configure("Treeview.Heading", background=PALETTE["panel3"], foreground=PALETTE["text"], font=("Segoe UI", 10, "bold"))

    def build_ui(self) -> None:
        self.notebook = ttk.Notebook(self.root)
        self.notebook.pack(fill="both", expand=True, padx=10, pady=10)

        self.tabmaster = tk.Frame(self.notebook, bg=PALETTE["bg"])
        self.tabmeta = tk.Frame(self.notebook, bg=PALETTE["bg"])
        self.tabimagem = tk.Frame(self.notebook, bg=PALETTE["bg"])
        self.tabaudio = tk.Frame(self.notebook, bg=PALETTE["bg"])
        self.tabvideo = tk.Frame(self.notebook, bg=PALETTE["bg"])
        self.tabeditor = tk.Frame(self.notebook, bg=PALETTE["bg"])
        self.tabdocumentos = tk.Frame(self.notebook, bg=PALETTE["bg"])
        self.tabpainel = tk.Frame(self.notebook, bg=PALETTE["bg"])

        self.notebook.add(self.tabmaster, text="Masterização")
        self.notebook.add(self.tabmeta, text="Meta")
        self.notebook.add(self.tabimagem, text="Imagem")
        self.notebook.add(self.tabaudio, text="Audio")
        self.notebook.add(self.tabvideo, text="Video")
        self.notebook.add(self.tabeditor, text="Editor")
        self.notebook.add(self.tabdocumentos, text="Documentos")
        self.notebook.add(self.tabpainel, text="Painel")

        self.build_master_tab()
        self.build_meta_tab()
        self.build_imagem_tab()
        self.build_audio_tab()
        self.build_video_tab()
        self.build_editor_tab()
        self.build_documentos_tab()
        self.build_painel_tab()

    def build_header(self, parent, titulo: str, subtitulo: str) -> None:
        container = ttk.Frame(parent)
        container.pack(fill="x", padx=16, pady=(14, 10))
        ttk.Label(container, text=titulo, style="Title.TLabel").pack(anchor="w")
        ttk.Label(container, text=subtitulo, style="Subtitle.TLabel").pack(anchor="w", pady=(2, 0))

    def build_placeholder_body(self, parent, texto: str) -> None:
        frame = ttk.LabelFrame(parent, text="Em construção", style="Soft.TLabelframe")
        frame.pack(fill="both", expand=True, padx=16, pady=(0, 16))
        ttk.Label(frame, text=texto, style="Subtitle.TLabel").pack(anchor="w", padx=10, pady=10)

    def build_master_tab(self) -> None:
        masterizacao.attach(self.tabmaster)

    def build_meta_tab(self) -> None:
        try:
            meta.attach(self.tabmeta)
        except Exception:
            self.build_header(self.tabmeta, "Meta", "Tratamento de meta dados de mídias.")
            self.build_placeholder_body(self.tabmeta, "Área para leitura, edição e limpeza de metadados de arquivos de áudio, imagem e vídeo.")

    def build_imagem_tab(self) -> None:
        try:
            imagem.attach(self.tabimagem)
        except Exception:
            self.build_header(self.tabimagem, "Imagem", "Conversão, redimensionamento e ícones.")
            self.build_placeholder_body(self.tabimagem, "Módulo para converter formatos de imagem, redimensionar e gerar ícones .ico com presets.")

    def build_audio_tab(self) -> None:
        try:
            audio.attach(self.tabaudio)
        except Exception:
            self.build_header(self.tabaudio, "Audio", "Conversor de áudio com modo automático e manual.")
            self.build_placeholder_body(self.tabaudio, "Conversor de arquivos de áudio entre formatos com presets de qualidade.")

    def build_video_tab(self) -> None:
        try:
            video.attach(self.tabvideo)
        except Exception:
            self.build_header(self.tabvideo, "Video", "Download de vídeo por link para MP4/MP3/WAV.")
            self.build_placeholder_body(self.tabvideo, "Ferramentas para baixar vídeos por link e extrair áudio.")

    def build_editor_tab(self) -> None:
        try:
            editor.attach(self.tabeditor)
        except Exception:
            self.build_header(self.tabeditor, "Editor", "Cortes, fades e ajustes rápidos.")
            self.build_placeholder_body(self.tabeditor, "Editor simples para cortes, fades e ajustes de tom.")

    def build_documentos_tab(self) -> None:
        try:
            documentos.attach(self.tabdocumentos)
        except Exception:
            self.build_header(self.tabdocumentos, "Documentos", "Conversões de PDF, Word, XML e JSON.")
            self.build_placeholder_body(self.tabdocumentos, "Conversões entre PDF, Word, XML e JSON para fluxos de documentos.")

    def build_painel_tab(self) -> None:
        self.build_header(self.tabpainel, "Painel", "Acompanhamento, logs e controle do sistema.")
        grid = ttk.Frame(self.tabpainel)
        grid.pack(fill="both", expand=True, padx=16, pady=(0, 16))
        grid.rowconfigure(0, weight=1)
        grid.rowconfigure(1, weight=1)
        grid.columnconfigure(0, weight=1)
        grid.columnconfigure(1, weight=1)

        cards = [
            ("Inspeção", "Leitura de informações técnicas e status dos módulos."),
            ("Fila", "Visão geral da fila de tarefas em andamento."),
            ("Configuração", "Preferências globais, caminhos e integrações."),
            ("Ajuda", "Guia rápido, status e suporte interno."),
        ]
        for idx, (titulo, texto) in enumerate(cards):
            card = ttk.LabelFrame(grid, text=titulo, style="Soft.TLabelframe")
            card.grid(row=idx // 2, column=idx % 2, padx=6, pady=6, sticky="nsew")
            ttk.Label(card, text=texto, style="Subtitle.TLabel").pack(anchor="w", padx=8, pady=8)


def main() -> None:
    root = tk.Tk()
    BoxProToolsApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
