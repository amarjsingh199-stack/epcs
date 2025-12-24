import tkinter
import pymysql
from tkinter import*
from tkinter import ttk
from tkinter import messagebox
from attendancedatasave import*
from attendancedatadelete import*
from attendancedatafind import*
from attendancedatashow import*
from attendancedataupdate import*
from attendancedatanevigate import*
def showappdashboard():
        
    t=tkinter.Tk()
    t.geometry('800x800')
    t.title('Attendance DashBoard')
    l=Canvas(t,height=750,width=750,bg='silver')
    l.place(x=20,y=20)
    l=Canvas(t,bg='silver')
    l.pack(fill='both',expand=True)
    
    
    head=Label(t,text='ATTENDANCE DATA FILES',font=('algerian',35 ,"bold",'underline','italic'),fg='black',bg='gray')
    head.place(x=150,y=10) 
    
    b1=Button(t,text='SAVE FILE',bd=10,width=15,fg='white',bg='black',font=('arial black',15,"bold",'italic'),command=showattendancedatasave)
    b1.place(x=100,y=200)
    b2=Button(t,text='DELETE FILE',bd=10,width=15,fg='white',bg='black',font=('arial black',15,"bold",'italic'),command=showattendancedelete)
    b2.place(x=100,y=300)
    b3=Button(t,text='FIND FILE',bd=10,width=15,fg='white',bg='black',font=('arial black',15,"bold",'italic'),command=showattandancefind)
    b3.place(x=100,y=400)
    b4=Button(t,text='SHOW DATA',bd=10,width=15,fg='white',bg='black',font=('arial black',15,"bold",'italic'),command=showattendanceshow)
    b4.place(x=400,y=200)
    b5=Button(t,text='UPDATA FILE',bd=10,width=15,fg='white',bg='black',font=('arial black',15,"bold",'italic'),command=showattandanceupdate)
    b5.place(x=400,y=300)
    b6=Button(t,text='NEVIGATE FILE',bd=10,width=15,fg='white',bg='black',font=('arial black',15,"bold",'italic'),command=showattendancedatanevigate)
    b6.place(x=400,y=400)
    t.mainloop()