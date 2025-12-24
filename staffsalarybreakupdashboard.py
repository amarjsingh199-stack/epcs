import tkinter
import pymysql
from tkinter import*
from tkinter import ttk
from tkinter import messagebox
from staffsalarybreakupsave import*
from staffsalarybreakupdelete import*
from staffsalarybreakupshow import*
from staffsalarybreakupfind import*
from staffsalarybreakupupdate import*
from staffsalarybreakupnevigate import*
def showstaffsalarybreakupdashboard():
        
    t=tkinter.Tk()
    t.geometry('800x800')
    t.title('Staff Salary breakup DashBoard')
    l=Canvas(t,height=750,width=750,bg='silver')
    l.place(x=20,y=20)
    l=Canvas(t,bg='silver')
    l.pack(fill='both',expand=True)
    
    
    head=Label(t,text='STAFF SALARY BREAKUP FILES',font=('algerian',35 ,"bold",'underline','italic'),fg='black',bg='gray')
    head.place(x=300,y=10) 
    
    b1=Button(t,text='SAVE FILE',bd=10,width=15,bg='WHITE',font=('arial black',15,"bold",'italic'),command=showstaffsalarybreakupsave)
    b1.place(x=100,y=200)
    b2=Button(t,text='DELETE FILE',bd=10,width=15,bg='WHITE',font=('arial black',15,"bold",'italic'),command=showstaffsalarybreakupdelete)
    b2.place(x=100,y=300)
    b3=Button(t,text='FIND FILE',bd=10,width=15,bg='WHITE',font=('arial black',15,"bold",'italic'),command=showstaffsalarybreakupfind)
    b3.place(x=100,y=400)
    b4=Button(t,text='SHOW DATA',bd=10,width=15,bg='WHITE',font=('arial black',15,"bold",'italic'),command=staffsalarybreakupshow)
    b4.place(x=400,y=200)
    b5=Button(t,text='UPDATA FILE',bd=10,width=15,bg='WHITE',font=('arial black',15,"bold",'italic'),command=showstaffsalarybreakupupdate)
    b5.place(x=400,y=300)
    b6=Button(t,text='NEVIGATE FILE',bd=10,width=15,bg='WHITE',font=('arial black',15,"bold",'italic'),command=showstaffsalarybreakupnevigate)
    b6.place(x=400,y=400)
    t.mainloop()