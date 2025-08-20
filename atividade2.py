#2.Um colega criou a janela principal do Tkinter, mas quando executa o programa, ela fecha imediatamente.
#Escreva a linha de código que faz a janela permanecer aberta aguardando interações do usuário.

#Atividade 2 - ok

import tkinter as tk 

# Janela Principal:

janela=tk.Tk()
janela.title("Atividade 2")
janela.geometry("300x300")

rotulo1=tk.Label(janela,text="Bem-vindo ao Site...",font=("Arial",12))
rotulo1.pack(pady=5)

rotulo2=tk.Label(janela,text="Para saber mais",font=("Arial",12))
rotulo2.pack(pady=5)

bnt_saber_mais=tk.Button(janela,text="Mais",font=("Arial",12))
bnt_saber_mais.pack(pady=5)

bnt_time=tk.Button(janela,text="Faça parte do nosso time!",font=("Arial",12))
bnt_time.pack(pady=5)

janela.mainloop()