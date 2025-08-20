#5.Em uma aplicação, ao clicar em um botão, você quer abrir uma nova janela chamada "Segunda Tela".
#Escreva o código em Tkinter que cria essa nova janela a partir da tela principal.

#Atividade 5 - ok

import tkinter as tk 

def seunda_tela():
    tela=tk.Tk()
    tela.title("Segunda tela")
    tela.geometry("350x350")

    rotulo1=tk.Label(tela,text="Segunda Pagina!",font=("Arial",12))
    rotulo1.pack(side="top",pady=5)

    bnt_fecha=tk.Button(tela,text="Fecha pagina",font=("Arial",12),command=tela.destroy)
    bnt_fecha.pack(side="bottom",pady=5)

principal=tk.Tk()
principal.title("Atividade 5")
principal.geometry("350x350")

rotulo2=tk.Label(principal,text="Tela Principal",font=("Arial",12))
rotulo2.pack(side="top",pady=5)

bnt_abrir=tk.Button(principal,text="Abrir",font=("Arial",12),command=seunda_tela)
bnt_abrir.pack(side="bottom",pady=5)

principal.mainloop()