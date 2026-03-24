# importando biblioteca
import tkinter as tk
from tkinter import messagebox

def submit():
    # Recuperando os dados dos campos de entrada
    nome = nome_entry.get()
    email = email_entry.get()

    # verificando qual radiobutton está selecionado
    linguagem_preferida = linguagem_var.get()

    # mostrando uma caixa de mensagem com os dados
    messagebox.showinfo(
        "Dados submetidos",
        f'Nome: {nome}\nEmail: {email}\nLinguagem preferida: {linguagem_preferida}'
    )

# Criando janela principal
root = tk.Tk() # instância | componente principal
root.title('Formulário de Inscrição')

# Criando um frame para conter os widgets
frame = tk.Frame(root)
frame.pack(padx=35, pady=15)

# Campo de entrada para nome
nome_label = tk.Label(frame, text='Nome')
nome_label.grid(row=0, column=0)

nome_entry = tk.Entry(frame)
nome_entry.grid(row=0, column=1)

# Campo de entrada de email
email_label = tk.Label(frame, text='Email')
email_label.grid(row=1, column=0)

email_entry = tk.Entry(frame)
email_entry.grid(row=1, column=1)

# Variável para armazenar a escolha da linguagem preferida
linguagem_label = tk.Label(frame, text='Linguagem Preferida:')
linguagem_label.grid(row=2, column=0)

linguagem_var = tk.StringVar(value='Python')

# Radiobuttons
python_radio = tk.Radiobutton(frame, text='Python', variable=linguagem_var, value='Python')
python_radio.grid(row=3, column=0)

java_radio = tk.Radiobutton(frame, text='Java', variable=linguagem_var, value='Java')
java_radio.grid(row=3, column=1)

gm_radio = tk.Radiobutton(frame, text='GameMaker', variable=linguagem_var, value='GM Language')
gm_radio.grid(row=3, column=2)

# Botão de Submissão
submit_button = tk.Button(frame, text='Submeter', command=submit)
submit_button.grid(row=4, columnspan=2, pady=10)

# inicializa o loop da gui
root.mainloop()