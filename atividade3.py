#3.Você quer adicionar um botão chamado "Clique aqui" na tela principal do programa.
#Escreva o código necessário para criar e exibir esse botão na janela.

#Atividade 3 - ok

import tkinter as tk 
from tkinter import ttk

# Janela Principal:

janela=tk.Tk()
janela.title("Atividade 3")
janela.geometry("300x300")

rotulo1=tk.Label(janela,text="Bem-vindo ao Site.",font=("Arial",12))
rotulo1.pack(pady=5)

bnt_aqui=tk.Button(janela,text="Clique aqui",font=("Arial",12))
bnt_aqui.pack(pady=5)

janela.mainloop()