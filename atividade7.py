#7.Em uma aplicação de calculadora, você precisa adicionar dois botões, um chamado "Somar" e outro chamado "Subtrair".
#Crie uma janela com esses dois botões lado a lado.

#Atividade 7 - ok

import tkinter as tk

janela=tk.Tk()
janela.title("Atividade 7")
janela.geometry("300x300")

rotulo1=tk.Label(janela,text="Calculadora",font=("Arial",12))
rotulo1.pack(pady=5)

bnt_soma=tk.Button(janela,text="Soma",font=("Arial",12))
bnt_soma.pack(side="left",padx=10)

bnt_sub=tk.Button(janela,text="Subtração")
bnt_sub.pack(side="left",padx=10)

janela.mainloop()