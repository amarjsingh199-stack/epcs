import tkinter
from tkinter import*
import pymysql
from tkinter import ttk
from tkinter import messagebox
from Finaldashboard import*
def adminuser():
        
    t=tkinter.Tk()
    t.geometry('800x800')
    t.title('screen')
    
    
    z=Canvas(t,width=800,height=800,bg='bisque')
    z.place(x=20,y=20)
    z=Canvas(t,bg='bisque')
    z.pack(fill='both',expand=True)
    
    
    head=Label(t,text='ENTER EPCS SYSTEM  :)',font=('algerian',30 ,"bold",'underline'),fg='black',bg='bisque')
    head.place(x=150,y=10)
    
    head=Label(t,text='Please Go Inside the System',font=('algerian',30 ,"bold",'underline'),fg='black',bg='Red')
    head.place(x=150,y=600) 
    
    b1=Button(t,text='Admin',bd=10,width=15,fg='white',bg='black',font=('broadway',15,"bold"),command=showfinaldashboard)
    b1.place(x=200,y=150)
    b2=Button(t,text='User',bd=10,width=15,fg='white',bg='black',font=('broadway',15,"bold"))
    b2.place(x=200,y=350)
    t.mainloop()