#importando blibioteca tkinter
from tkinter import *
from tkinter import ttk
#criando a janela

Janela = Tk()
Janela.title("Calculadora")
Janela.geometry("235x310")

#cores

cor1 = "#525e70" #Cinza
cor2 = "#feffff" #Branco
cor3 = "#38576b" #Azul
cor4 = "#403e52" #Roxo
cor5 = "#e06636" #Laranja



#Frames
frame_tela = Frame(Janela, width=235, height=50,bg=cor1)
frame_tela.grid(row=0, column=0)

frame_corpo = Frame(Janela, width=235, height=268,bg=cor2)
frame_corpo.grid(row=1, column=0)

# variavel global
todos_valores = ''
#logica

def calcular(valor):
    global todos_valores

    if valor == "C":
        todos_valores = ""
        valor_texto.set("")

    elif valor == "=":
        try:
            resultado = str(eval(todos_valores))
            
            print("Resultado:", resultado)  
            
            valor_texto.set(resultado)     
            todos_valores = resultado

        except Exception as erro:
            print("Erro:", erro)
            valor_texto.set("Erro")
            todos_valores = ""

    else:
        todos_valores += str(valor)
        valor_texto.set(todos_valores)
   


#label
valor_texto = StringVar()
app_label = Label(frame_tela, textvariable=valor_texto, width=16, height=2, padx=7, relief=FLAT, anchor='e', justify=RIGHT, font=('Ivy 18 '), bg=cor1, fg=cor2)
app_label.place(x=0, y=0)




#botoes 


b_1 = Button(frame_corpo, command=lambda: calcular('C'), text="C", width=20, height=2, bg=cor3, font=('ivy 13 bold'), relief=RAISED, overrelief=RIDGE)
b_1.place(x=0, y=0)
b_2 = Button(frame_corpo, command = lambda: calcular('%'), text="%", width=8, height=2, bg=cor3, font=('ivy 13 bold'), relief=RAISED, overrelief=RIDGE)
b_2.place(x=118, y=0)
b_3 = Button(frame_corpo, command = lambda: calcular('/'),text="/", width=8, height=2, bg=cor5, fg=cor2, font=('ivy 13 bold'), relief=RAISED, overrelief=RIDGE)
b_3.place(x=177, y=0)

b_4 = Button(frame_corpo, command = lambda: calcular('7'),text="7", width=5, height=2, bg=cor3, font=('ivy 13 bold'), relief=RAISED, overrelief=RIDGE)
b_4.place(x=0, y=52)
b_5 = Button(frame_corpo, command = lambda: calcular('8'),text="8", width=5, height=2, bg=cor3, font=('ivy 13 bold'), relief=RAISED, overrelief=RIDGE)
b_5.place(x=59, y=52)
b_6 = Button(frame_corpo, command = lambda: calcular('9'),text="9", width=5, height=2, bg=cor3, font=('ivy 13 bold'), relief=RAISED, overrelief=RIDGE)
b_6.place(x=118, y=52)
b_7= Button(frame_corpo, command = lambda: calcular('*'),text="*", width=8, height=2, bg=cor5, fg=cor2, font=('ivy 13 bold'), relief=RAISED, overrelief=RIDGE)
b_7.place(x=177, y=52)

b_8 = Button(frame_corpo, command = lambda: calcular('4'),text="4", width=5, height=2, bg=cor3, font=('ivy 13 bold'), relief=RAISED, overrelief=RIDGE)
b_8.place(x=0, y=104)
b_9 = Button(frame_corpo, command = lambda: calcular('5'),text="5", width=5, height=2, bg=cor3, font=('ivy 13 bold'), relief=RAISED, overrelief=RIDGE)
b_9.place(x=59, y=104)
b_10 = Button(frame_corpo, command = lambda: calcular('6'),text="6", width=5, height=2, bg=cor3, font=('ivy 13 bold'), relief=RAISED, overrelief=RIDGE)
b_10.place(x=118, y=104)
b_11 = Button(frame_corpo, command = lambda: calcular('-'),text="-", width=8, height=2, bg=cor5, fg=cor2, font=('ivy 13 bold'), relief=RAISED, overrelief=RIDGE)
b_11.place(x=177, y=104)

b_12 = Button(frame_corpo, command = lambda: calcular('1'),text="1", width=5, height=2, bg=cor3, font=('ivy 13 bold'), relief=RAISED, overrelief=RIDGE)
b_12.place(x=0, y=156)
b_13 = Button(frame_corpo, command = lambda: calcular('2'),text="2", width=5, height=2, bg=cor3, font=('ivy 13 bold'), relief=RAISED, overrelief=RIDGE)
b_13.place(x=59, y=156)
b_14 = Button(frame_corpo, command = lambda: calcular('3'),text="3", width=5, height=2, bg=cor3, font=('ivy 13 bold'), relief=RAISED, overrelief=RIDGE)
b_14.place(x=118, y=156)
b_15 = Button(frame_corpo, command = lambda: calcular('+'),text="+", width=8, height=2, bg=cor5, fg=cor2, font=('ivy 13 bold'), relief=RAISED, overrelief=RIDGE)
b_15.place(x=177, y=156)

b_16 = Button(frame_corpo, command = lambda: calcular('0'),text="0", width=20, height=2, bg=cor3, font=('ivy 13 bold'), relief=RAISED, overrelief=RIDGE)
b_16.place(x=0, y=208)
b_17 = Button(frame_corpo, command = lambda: calcular('.'),text=".", width=8, height=2, bg=cor3, font=('ivy 13 bold'), relief=RAISED, overrelief=RIDGE)
b_17.place(x=118, y=208)
b_18 = Button(frame_corpo, command = lambda: calcular('='),text="=", width=8, height=2, bg=cor5, fg=cor2, font=('ivy 13 bold'), relief=RAISED, overrelief=RIDGE)
b_18.place(x=177, y=208)



    





Janela.mainloop()
