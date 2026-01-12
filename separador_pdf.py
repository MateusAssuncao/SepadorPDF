import os
import tkinter as tk
from tkinter import filedialog, messagebox, ttk
from pypdf import PdfReader, PdfWriter
import threading


class SeparadorPDF:
    def __init__(self, root):
        self.root = root
        self.root.title("Separador de Páginas PDF - Nomes Individuais")
        self.root.geometry("600x650") # Aumentei a altura para caber a lista
        self.root.resizable(False, False)
        
        self.pdf_path = None
        self.output_folder = None
        
        main_frame = tk.Frame(root, padx=20, pady=20)
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Título
        tk.Label(main_frame, text="Separador de Páginas PDF", font=("Arial", 16, "bold")).pack(pady=(0, 10))
        
        # 1. Seleção de PDF
        pdf_frame = tk.Frame(main_frame)
        pdf_frame.pack(fill=tk.X, pady=5)
        tk.Label(pdf_frame, text="Arquivo PDF:", font=("Arial", 10, "bold")).pack(anchor=tk.W)
        
        pdf_select_frame = tk.Frame(pdf_frame)
        pdf_select_frame.pack(fill=tk.X)
        self.pdf_label = tk.Label(pdf_select_frame, text="Nenhum arquivo selecionado", bg="white", relief=tk.SUNKEN, anchor=tk.W, padx=5)
        self.pdf_label.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 5))
        tk.Button(pdf_select_frame, text="Selecionar PDF", command=self.selecionar_pdf, bg="#4CAF50", fg="white").pack(side=tk.RIGHT)
        
        self.info_label = tk.Label(main_frame, text="", font=("Arial", 9), fg="blue")
        self.info_label.pack()

        # 2. Seleção de Pasta
        output_frame = tk.Frame(main_frame)
        output_frame.pack(fill=tk.X, pady=5)
        tk.Label(output_frame, text="Pasta de saída:", font=("Arial", 10, "bold")).pack(anchor=tk.W)
        
        output_select_frame = tk.Frame(output_frame)
        output_select_frame.pack(fill=tk.X)
        self.output_label = tk.Label(output_select_frame, text="Nenhuma pasta selecionada", bg="white", relief=tk.SUNKEN, anchor=tk.W, padx=5)
        self.output_label.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 5))
        tk.Button(output_select_frame, text="Selecionar Pasta", command=self.selecionar_pasta, bg="#2196F3", fg="white").pack(side=tk.RIGHT)

        # 3. Nomes Individuais (NOVO)
        names_frame = tk.Frame(main_frame)
        names_frame.pack(fill=tk.BOTH, expand=True, pady=10)
        tk.Label(names_frame, text="Nomes das páginas (um por linha):", font=("Arial", 10, "bold")).pack(anchor=tk.W)
        tk.Label(names_frame, text="Se deixar em branco, usará 'Pagina_001', etc.", font=("Arial", 8), fg="gray").pack(anchor=tk.W)
        
        self.names_text = tk.Text(names_frame, height=8, font=("Arial", 10))
        self.names_text.pack(fill=tk.BOTH, expand=True, pady=5)
        
        # Scrollbar para o texto
        scrollbar = tk.Scrollbar(self.names_text)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.names_text.config(yscrollcommand=scrollbar.set)

        # 4. Progresso e Botão
        self.progress = ttk.Progressbar(main_frame, mode='determinate')
        self.progress.pack(fill=tk.X, pady=10)
        
        self.progress_label = tk.Label(main_frame, text="", font=("Arial", 9))
        self.progress_label.pack()
        
        self.btn_separar = tk.Button(main_frame, text="SEPARAR E RENOMEAR", command=self.separar_paginas, 
                                     bg="#FF5722", fg="white", font=("Arial", 12, "bold"), state=tk.DISABLED, height=2)
        self.btn_separar.pack(fill=tk.X, pady=5)

    def selecionar_pdf(self):
        filepath = filedialog.askopenfilename(filetypes=[("PDF files", "*.pdf")])
        if filepath:
            self.pdf_path = filepath
            self.pdf_label.config(text=os.path.basename(filepath))
            try:
                reader = PdfReader(filepath)
                self.info_label.config(text=f"✓ PDF com {len(reader.pages)} página(s)")
                self.verificar_pronto()
            except: pass

    def selecionar_pasta(self):
        folder = filedialog.askdirectory()
        if folder:
            self.output_folder = folder
            self.output_label.config(text=folder)
            self.verificar_pronto()

    def verificar_pronto(self):
        if self.pdf_path and self.output_folder:
            self.btn_separar.config(state=tk.NORMAL)

    def separar_paginas(self):
        thread = threading.Thread(target=self._processar_pdf)
        thread.start()

    def _processar_pdf(self):
        try:
            self.btn_separar.config(state=tk.DISABLED)
            reader = PdfReader(self.pdf_path)
            total_pages = len(reader.pages)
            
            # Pegar lista de nomes digitados
            nomes_digitados = self.names_text.get("1.0", tk.END).splitlines()
            nomes_digitados = [n.strip() for n in nomes_digitados if n.strip()]
            
            for i in range(total_pages):
                # Define o nome do arquivo
                if i < len(nomes_digitados):
                    nome_base = nomes_digitados[i]
                else:
                    nome_base = f"Pagina_{i + 1:03d}"
                
                # Garante que o nome termina com .pdf
                if not nome_base.lower().endswith(".pdf"):
                    nome_base += ".pdf"

                # Limpa caracteres inválidos para nomes de arquivos no Windows
                for char in '<>:"/\\|?*':
                    nome_base = nome_base.replace(char, "")

                # Atualiza interface
                progress_percent = ((i + 1) / total_pages) * 100
                self.progress['value'] = progress_percent
                self.progress_label.config(text=f"Salvando: {nome_base}")
                self.root.update_idletasks()
                
                writer = PdfWriter()
                writer.add_page(reader.pages[i])
                output_path = os.path.join(self.output_folder, nome_base)
                
                with open(output_path, 'wb') as f:
                    writer.write(f)
            
            messagebox.showinfo("Sucesso", "Todas as páginas foram separadas e renomeadas!")
            self.progress['value'] = 0
            self.progress_label.config(text="")
            self.btn_separar.config(state=tk.NORMAL)
            
        except Exception as e:
            messagebox.showerror("Erro", str(e))
            self.btn_separar.config(state=tk.NORMAL)

if __name__ == "__main__":
    root = tk.Tk()
    app = SeparadorPDF(root)
    root.mainloop()