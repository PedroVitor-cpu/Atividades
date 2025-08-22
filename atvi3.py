#Atividade 3 – Identificador de números
#Situação: Um professor de matemática quer um programa que diga se um número é positivo,
#negativo ou igual a zero.

#OK

import tkinter as tk
from tkinter import messagebox

janela=tk.Tk()
janela.title("Identificador de números")
janela.geometry("350x350")

#messagebox.showinfo->abri uma telinha de aviso informação.
#messagebox.showerror->abri uma telinha de aviso de error.

#Dados que Usuário Fornecer é por meio tk.Entry,por exemplo nessa atividade é entry_n.
#get->Usado para obter o Valor de texto inserido pelo Usuário ou contido no widget(widget como Entry e Text).

def verficar():
    n=int(entry_n.get())
    if n>0:
        messagebox.showinfo("Resultado","Número positivo")#Resultado é o titulo da janela,número positivo é o texto dentro da janela.
    elif n==0:
        messagebox.showinfo("Resultado","Número igual a zero")
    else:
        messagebox.showerror("Resultado","Número negativo")


rotulo=tk.Label(janela,text="Digite um número",font=("Arial",12))
rotulo.pack(pady=5)

entry_n=tk.Entry(janela,width=30)
entry_n.pack(pady=5)

#command->para chama uma função crianda.

bnt_identificador=tk.Button(janela,text="Identificador",font=("Arial",12),command=verficar)
bnt_identificador.pack(pady=20)

janela.mainloop()