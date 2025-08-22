#Atividade 1 – Controle de acesso por idade
#Situação:Uma empresa precisa de um programa para verificar se a pessoa tem idade suficiente
#para entrar em um evento que exige ser maior de idade.

#OK

import tkinter as tk
from tkinter import messagebox

janela=tk.Tk()
janela.title("Verificação de Idade do Usuário")
janela.geometry("300x300")

def verificacao():
    idade=int(caixa.get())
    if idade>=18:
        messagebox.showinfo(janela,"Você é maior de idade!")
    else:
        messagebox.showinfo(janela,"Você é menor de idade!")

rotulo=tk.Label(janela,text="Digite sua idade")
rotulo.pack(pady=5)

caixa=tk.Entry(janela,width=30)
caixa.pack(pady=5)

bnt_verificar=tk.Button(janela,text="Verificar",font=("Arial",12),command=verificacao)
bnt_verificar.pack(padx=5)

janela.mainloop()