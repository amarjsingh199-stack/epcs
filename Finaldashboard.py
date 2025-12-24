import tkinter
import pymysql
from tkinter import*
from tkinter import ttk
from tkinter import messagebox
from Companydashboard import *
from departmentdashboard import*
from staffdashboard import*
from staffsalarybreakupdashboard import*
from leaveinfodashboard import*
from leaveappdashboard import*
from appdashboard import*
from salarycaldashboard import*
def showfinaldashboard():
        
    t=tkinter.Tk()
    t.geometry('800x800')
    t.title('Final Dashboard')
    
    l=Canvas(t,height=750,width=750,bg='lemonchiffon')
    l.place(x=20,y=20)
    l=Canvas(t,bg='lemonchiffon')
    l.pack(fill='both',expand=True)
    
    head=Label(t,text='EPCS SYSTEM',font=('goudy stout',30 ,"bold",'underline'),fg='black',bg='lemonchiffon')
    head.place(x=150,y=10) 
    
    
    b1=Button(t,text='Company',bd=10,width=15,fg='black',bg='coral',font=('broadway',15,"bold"),command=showcompanydashboard)
    b1.place(x=100,y=100)
    b2=Button(t,text='Department',bd=10,width=15,fg='black',bg='coral',font=('broadway',15,"bold"),command=showdepartmentdashboard)
    b2.place(x=100,y=200)
    b3=Button(t,text='Staff',bd=10,width=15,fg='black',bg='coral',font=('broadway',15,"bold"),command=showstaffdashboard)
    b3.place(x=100,y=300)
    b4=Button(t,text='Staff Salary Breakup',bd=10,width=18,fg='black',bg='coral',font=('broadway',15,"bold"),command=showstaffsalarybreakupdashboard)
    b4.place(x=100,y=400)
    
    b5=Button(t,text='Leave Info',bd=10,width=15,fg='black',bg='coral',font=('broadway',15,"bold"),command=showleaveinfodashboard)
    b5.place(x=500,y=100)
    b6=Button(t,text='Leave Appplication',bd=10,width=15,fg='black',bg='coral',font=('broadway',15,"bold"),command=showleaveappdashboard)
    b6.place(x=500,y=200)
    b7=Button(t,text='Attendance Info',bd=10,width=15,fg='black',bg='coral',font=('broadway',15,"bold"),command=showappdashboard)
    b7.place(x=500,y=300)
    b8=Button(t,text='Salary Calculation',bd=10,width=15,fg='black',bg='coral',font=('broadway',15,"bold"),command=showsalarycaldashboard)
    b8.place(x=500,y=400)
    
    b9=Button(t,text='USER',bd=10,width=15,fg='white',bg='black',font=('broadway',15,"bold"))
    b9.place(x=250,y=500)
    
    t.mainloop()