#10.Você quer fazer um botão que, ao ser clicado, fecha a janela principal.
#Crie o programa em Tkinter com um botão chamado "Sair", que encerra a aplicação.

# Atividade 10 - ok

import tkinter as tk

janela=tk.Tk()
janela.title("Atividade 10")
janela.geometry("400x300")

rotulo1=tk.Label(janela,text="Para fecha a tela")
rotulo1.pack(pady=5)

bnt_sair=tk.Button(janela,text="Sair",font=("Arial",12),command=janela.destroy)
bnt_sair.pack(pady=5)

janela.mainloop()