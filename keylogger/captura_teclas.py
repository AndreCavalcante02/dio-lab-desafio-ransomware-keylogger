import tkinter as tk
from tkinter import messagebox
from pathlib import Path

# Caminho do arquivo de registros
ARQUIVO_REGISTRO = (
    Path(__file__).parent / "registros" / "captura.txt"
)

# Cria a janela principal
janela = tk.Tk()

# Configurações da janela
janela.title("Demonstração Educacional - Captura de Teclas")
janela.geometry("600x400")

# Identificação da aplicação
titulo = tk.Label(
    janela,
    text="Laboratório Educacional de Captura de Teclas",
    font=("Arial", 14, "bold")
)
titulo.pack(pady=20)

# Aviso de transparência
aviso = tk.Label(
    janela,
    text="A captura ocorre somente neste campo de texto.",
    font=("Arial", 10)
)
aviso.pack(pady=10)

# Campo de texto
campo_texto = tk.Text(
    janela,
    height=10,
    width=60,
    font=("Arial", 11)
)
campo_texto.pack(pady=10)

# Mantém o cursor no campo de texto
campo_texto.focus_set()

def salvar_registro():
    texto = campo_texto.get("1.0", tk.END).strip()

    if not texto:
        messagebox.showwarning(
            "Aviso",
            "Digite algum texto antes de salvar."
        )
        return

    ARQUIVO_REGISTRO.parent.mkdir(parents=True, exist_ok=True)

    with ARQUIVO_REGISTRO.open("a", encoding="utf-8") as arquivo:
        arquivo.write(texto + "\n")

    messagebox.showinfo(
        "Registro salvo",
        "O texto foi salvo com sucesso!"
    )

# Botão para salvar o registro voluntariamente
botao_salvar = tk.Button(
    janela,
    text="Salvar registro",
    command=salvar_registro,
    font=("Arial", 11, "bold")
)
botao_salvar.pack(pady=10)

# Botão para limpar o campo de texto
def limpar_campo():
    campo_texto.delete("1.0", tk.END)

botao_limpar = tk.Button(
    janela,
    text="Limpar campo",
    command=limpar_campo,
    font=("Arial", 11)
)
botao_limpar.pack(pady=5)

# Inicia a interface gráfica
janela.mainloop()


