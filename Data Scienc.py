import tkinter
from tkinter import *
from tkinter import ttk
import matplotlib.pyplot as plt
from tkinter import PhotoImage
from tkinter import messagebox
t=tkinter.Tk()
t.title("Data Science")
t.geometry("900x900")

names=[]
salary=[]
def additems():
    global names
    global salary
    names.append(e1.get())
    salary.append(int(e2.get()))
    messagebox.showinfo('Hi,Data Added')
    e1.delete(0,END)
    e2.delete(0,END)
def makechart():
    global names
    global salary
    plt.xlabel('names')
    plt.ylabel('salary')
    plt.bar(names,salary)
    plt.savefig('salarydata.png')
    messagebox.showinfo('Hi','chart saved')   
def showchart():
    img=PhotoImage(file='salarydata.png')
    B.config(image=img)
    B.image=img    
a=Label(t,text='Name')
a.place(x=50,y=50)
e1=Entry(t,width=20)
e1.place(x=100,y=50)

b=Label(t,text='Salary')
b.place(x=50,y=100)
e2=Entry(t,width=20)
e2.place(x=100,y=100)

b1=Button(t,text='Add to List',command=additems)
b1.place(x=50,y=200)

b2=Button(t,text='Make chart',command=makechart)
b2.place(x=50,y=250)
b3=Button(t,text='Showchart',command=showchart)
b3.place(x=50,y=300)

B=Label(t,text='Chart is Here',bg='coral',font=('comic sans ms',20,'bold'))
B.place(x=300,y=50)

t.mainloop()