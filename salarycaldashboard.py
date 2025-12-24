import tkinter
import pymysql
from tkinter import*
from tkinter import ttk
from tkinter import messagebox
from salarycalculationsave import*
from salarycalculationdelete import*
from salarycalculationfind import*
from salarycalculationshow import*
from salarycalculationupdate import*
from salarycalculationnevigate import*
def showsalarycaldashboard():
        
    t=tkinter.Tk()
    t.geometry('800x800')
    t.title('Salary Calculate DashBoard')
    l=Canvas(t,height=750,width=750,bg='silver')
    l.place(x=20,y=20)
    l=Canvas(t,bg='silver')
    l.pack(fill='both',expand=True)
    
    
    head=Label(t,text='SALARYCALCULATE FILES',font=('algerian',35 ,"bold",'underline','italic'),fg='black',bg='gray')
    head.place(x=100,y=10) 
    
    b1=Button(t,text='SAVE FILE',bd=10,width=15,fg='white',bg='black',font=('arial black',15,"bold",'italic'),command=showsalarycalculationsave)
    b1.place(x=100,y=200)
    b2=Button(t,text='DELETE FILE',bd=10,width=15,fg='white',bg='black',font=('arial black',15,"bold",'italic'),command=showsalarycalculationdelete)
    b2.place(x=100,y=300)
    b3=Button(t,text='FIND FILE',bd=10,width=15,fg='white',bg='black',font=('arial black',15,"bold",'italic'),command=showsalarycalculationfind)
    b3.place(x=100,y=400)
    b4=Button(t,text='SHOW DATA',bd=10,width=15,fg='white',bg='black',font=('arial black',15,"bold",'italic'),command=showsalarycalculationshow)
    b4.place(x=400,y=200)
    b5=Button(t,text='UPDATA FILE',bd=10,width=15,fg='white',bg='black',font=('arial black',15,"bold",'italic'),command=showsalarycalculationupdate)
    b5.place(x=400,y=300)
    b6=Button(t,text='NEVIGATE FILE',bd=10,width=15,fg='white',bg='black',font=('arial black',15,"bold",'italic'),command=showsalarycalculationnevigate)
    b6.place(x=400,y=400)
    t.mainloop()