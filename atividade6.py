#6.Você está criando um formulário simples para coletar o nome do usuário.
#Faça um programa em Tkinter com uma janela contendo um rótulo (Label) escrito "Digite seu nome:" e uma caixa de texto (Entry) logo abaixo.

#Atividade 6 - ok

import tkinter as tk 


janela=tk.Tk()
janela.title("Atividade 6")
janela.geometry("300x300")

nome=tk.Label(janela,text="Digite seu nome",font=("Arial",12))
nome.pack(pady=5)

caixa=tk.Entry(janela,width=40)
caixa.pack(pady=5)

janela.mainloop()

