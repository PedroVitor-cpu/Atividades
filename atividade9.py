#9.Você deseja deixar a janela de um programa mais amigável.
#Crie uma janela com tamanho 400x300 e um título personalizado ("Minha Aplicação Tkinter").

#Atividade 9 - ok

import tkinter as tk

janela=tk.Tk()
janela.title("Atividade 9")
janela.geometry("400x300")
janela.configure(bg= "#a6c2d3")

titulo=tk.Label(janela,text="Minha Aplicação Tkinter",font=("Arial",22),fg= "#2911C5",bg= "#a6c2d3")
titulo.pack(side="top",pady=5)

janela.mainloop()