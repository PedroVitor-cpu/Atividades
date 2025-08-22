#Atividade 2 – Resultado escolar
#Situação: Uma escola quer automatizar o sistema de boletins. O programa deve dizer ao aluno se
#ele está aprovado, em recuperação ou reprovado, com base na nota final.

#OK

import tkinter as tk
from tkinter import messagebox

janela=tk.Tk()
janela.title("Sistema de Boletins")
janela.geometry("350x350")

#messagebox.showinfo->abri uma telinha de aviso informação.
#messagebox.showerror->abri uma telinha de aviso de error.

#Dados que Usuário fornecer é por meio da tk.Entry,por exemplo nessa atividade é entry_nota.
#get->Usando para obter o Valor de texto inserido pelo Usuário ou contido no widget(widget como Entry e Text).

def media():
    nota_final=int(entry_nota.get())
    if nota_final>=7:
        janela.title("Resultado")
        messagebox.showinfo("Resultado","Aprovador")#Resultado o titulo da janela,Aprovador é o texto dentro da janela.
    elif nota_final>=5 and nota_final<=6.9:
        messagebox.showinfo("Resultado","Recuperação")
    else:
        messagebox.showerror("Resultado","Reprovador")

rotulo=tk.Label(janela,text="Nota final(0 a 10)",font=("Arial",12))
rotulo.pack(pady=5)

entry_nota=tk.Entry(janela,width=30)
entry_nota.pack(padx=5)

#command->para chama uma função crianda.

bnt_resultado=tk.Button(janela,text="Resultado",font=("Arial",12),command=media)
bnt_resultado.pack(pady=20)

janela.mainloop()

