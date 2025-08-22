# Atividade 5 – Cardápio interativo
# Situação: Um restaurante quer um sistema simples para mostrar os preços dos produtos do
# cardápio. O cliente escolhe digitando um número.

#OK

import tkinter as tk
from tkinter import messagebox

janela=tk.Tk()
janela.title("Cardápio Interativo")
janela.geometry("350x350")

#messagebox.showinfo->abri uma telinha de aviso informação.

#Dados que Usuário Fornecer é por meio da tk.Entry,por exemplo nessa atividade é entry_escolha.
#get->Usado para obter o Valor de texto inserido pelo Usuário ou contido no widget.(widget como Entry e Text)

def cardapio():
    pedido=int(entry_escolha.get())
    if pedido==1:
        messagebox.showinfo("Pedido","Pizza-R$30,00")#Pedido é o titulo da janela,Pizza-R#30,00 é o texto dentro da janela.
    elif pedido==2:
        messagebox.showinfo("Pedido","Hambúrguer-R$20,00")
    elif pedido==3:
        messagebox.showinfo("Pedido","Refrigerante-R$5,00")
    else:
        messagebox.showinfo("Pedido","Opção inválida")


menu=tk.Label(janela,text='''
----------Cardápio----------
1-Pizza-R$ 30,00
2-Hambúrguer-R$20,00
3-Refrigerante-R$5,00
''',font=("Arial",12))

menu.pack(pady=5)

entry_escolha=tk.Entry(janela,width=30)
entry_escolha.pack(padx=5)

#command->para chama uma função crianda.

bnt_confirma=tk.Button(janela,text="Confirma",font=("Arial",12),command=cardapio)
bnt_confirma.pack(pady=20)

janela.mainloop()