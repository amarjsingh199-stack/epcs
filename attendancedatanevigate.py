import tkinter
import pymysql
from tkinter import*
from tkinter import ttk
from tkinter import messagebox
def showattendancenevigate():
    

    t=tkinter.Tk()
    t.geometry('800x800')
    t.title('Nevigate')
    
    l=Canvas(t,height=750,width=750,bg='pink')
    l.place(x=20,y=20)
    l=Canvas(t,bg='pink')
    l.pack(fill='both',expand=True)
    
    def close():
        t.destroy()
    
    xa=[]
    xb=[]
    xc=[]
    xd=[]
    
    
    i=0
    def firstdata():
        global i
        i=0  
        e1.delete(0,100)
        e2.delete(0,100)
        e3.delete(0,100)
        e4.delete(0,100)
        
        
        e1.insert(0,xa[i])
        e2.insert(0,xb[i])
        e3.insert(0,xc[i])
        e4.insert(0,xd[i])
        
        
        
    def nextdata():
        global i
        i=i+1  
        e1.delete(0,100)
        e2.delete(0,100)
        e3.delete(0,100)
        e4.delete(0,100)
        
        e1.insert(0,xa[i])
        e2.insert(0,xb[i])
        e3.insert(0,xc[i])
        e4.insert(0,xd[i])
        
        
    def prevdata():
        global i
        i=i-1  
        e1.delete(0,100)
        e2.delete(0,100)
        e3.delete(0,100)
        e4.delete(0,100)
        
        e1.insert(0,xa[i])
        e2.insert(0,xb[i])
        e3.insert(0,xc[i])
        e4.insert(0,xd[i])
        
       
    def lastdata():
        global i
        i=len(xa)-1 
        e1.delete(0,100)
        e2.delete(0,100)
        e3.delete(0,100)
        e4.delete(0,100)
        
        e1.insert(0,xa[i])
        e2.insert(0,xb[i])
        e3.insert(0,xc[i])
        e4.insert(0,xd[i])
        
            
    def filldata():
        db=pymysql.connect(host='localhost',user='root',password='root',database='epcs')
        cur=db.cursor()
        sql="select * from attendancedata"
        cur.execute(sql)
        data=cur.fetchall()
        for r in data:
            xa.append(r[0])
            xb.append(r[1])
            xc.append(r[2])
            xd.append(r[3])
            
        db.close()
    
    head=Label(t,text='ATTENDANCE NEVIGATE DATA',font=('impect',30 ,"bold",'underline'),fg='GRAY',bg='PINK')
    head.place(x=500,y=10) 
    
    
    a=Label(t,text='Staffid:-',font=('arial black',20,"bold",'underline'),fg='black',bg='PINK')
    a.place(x=450,y=140)
    e1=ttk.Combobox(t)
    e1.place(x=650,y=150)
    filldata()
    
    b=Label(t,text='Data of Present:-',font=('arial black',20,"bold",'underline'),fg='black',bg='PINK')
    b.place(x=50,y=350)
    e2=Entry(t,width=20)
    e2.place(x=50,y=450)
    c=Label(t,text='Month:-',font=('arial black',20,"bold",'underline'),fg='black',bg='PINK')
    c.place(x=400,y=350)
    e3=Entry(t,width=20)
    e3.place(x=400,y=450)
    showmoth()
    d=Label(t,text='Status:-',font=('arial black',20,"bold",'underline'),fg='black',bg='PINK')
    d.place(x=600,y=350)
    e4=Entry(t,width=20)
    e4.place(x=600,y=450)
    
    b1=Button(t,text='First',bd=5,width=20,fg='black',bg='PINK',font=('arial black',10,"bold",'italic'),command=firstdata)
    b1.place(x=50,y=550)
    b2=Button(t,text='Next',bd=5,width=20,fg='black',bg='PINK',font=('arial black',10,"bold",'italic'),command=nextdata)
    b2.place(x=300,y=550)
    b3=Button(t,text='previous',bd=5,width=20,fg='black',bg='PINK',font=('arial black',10,"bold",'italic'),command=prevdata)
    b3.place(x=600,y=550)
    b4=Button(t,text='Last',bd=5,width=20,fg='black',bg='PINK',font=('arial black',10,"bold",'italic'),command=lastdata)
    b4.place(x=900,y=550)
    b5=Button(t,text='Close',bd=5,width=20,fg='black',bg='white',font=('arial black',10,"bold",'italic'),command=close)
    b5.place(x=50,y=600)
    filldata()
    t.mainloop()