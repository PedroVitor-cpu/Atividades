# Atividade 4 – Sistema de senha
# Situação: Um sistema de segurança precisa verificar se a senha digitada pelo usuário está correta.
# A senha correta é '1234'.

#OK

import tkinter as tk
from tkinter import messagebox

janela=tk.Tk()
janela.title("Sistema de senha")
janela.geometry("350x350")

#messagebox.showinfo->abri uma telinha de informação.
#messagebox.showerror->abri uma telinha de error.
#messagebox.showwarning->abri uma telinha de aviso.
#messagebox.askquestion->abri uma tela para faça pergunta.

#Dados que Usuário Fornecer é por meio tk.Entry,por exemplo nessa atividade é entry_senha.
#get->Usado para obter o Valor de texto inserido pelo Usuário ou contido no widget(widget como Entry e Text).

def verificar():
    n=(entry_senha.get())
    if n=="1234":
        messagebox.showinfo("Resultado","Acesso Permitido")#Resultado é o titulo da janela,Acesso Permitido é o texto dentro da janela.
    else:
        messagebox.showerror("Resultado","Acesso negado")

rotulo=tk.Label(janela,text="Senha",font=("Arial",12))
rotulo.pack(pady=5)

#show->Para ocultar o texto digitado e exibir um caractere de asterisco(ou outro caractere)no lugar.
#como mostrando abaixo para ocultar a senhar.

entry_senha=tk.Entry(janela,show='*',width=30)
entry_senha.pack(padx=5)

#command->para chama uma função crianda.

bnt_confirma=tk.Button(janela,text="Confirma",font=("Arial",12),command=verificar)
bnt_confirma.pack(pady=20)

janela.mainloop()
