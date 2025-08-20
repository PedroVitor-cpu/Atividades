#8.Imagine que você está desenvolvendo um programa de aviso.
#Crie uma janela com um rótulo (Label) escrito "Atenção!" em fonte grande e em vermelho.

#Atividade 8 - ok

import tkinter as tk

janela=tk.Tk()
janela.title("Atividade 8")
janela.geometry("300x300")

rotulo=tk.Label(janela,text="Atenção!",font=("Arial",20,),fg= "#c80a0a")
rotulo.pack(pady=5)

janela.mainloop()