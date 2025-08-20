#4.Você adicionou um rótulo (Label) e um botão, mas eles não aparecem corretamente organizados na tela.
#Mostre como usar o método correto (pack) para posicionar esses widgets dentro da janela principal.

#Atividade 4 - ok

import tkinter as tk 

# Janela Principal:

janela=tk.Tk()
janela.title("Atividade 4")
janela.geometry("300x300")

rotulo1=tk.Label(janela,text="Bem-vindo ao Site...",font=("Arial",12))
rotulo1.pack(side="top",pady=20)

bnt_saber_mais=tk.Button(janela,text="Mais",font=("Arial",12))
bnt_saber_mais.pack(side="bottom",pady=15)



janela.mainloop()