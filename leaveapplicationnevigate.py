import tkinter
import pymysql
from tkinter import*
from tkinter import ttk
from tkinter import messagebox
def showleaveapplicationnevigate():
        
    t=tkinter.Tk()
    t.geometry('800x800')
    t.title('Nevigate')
    
    l=Canvas(t,height=750,width=750,bg='orange')
    l.place(x=20,y=20)
    l=Canvas(t,bg='orange')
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
        sql="select * from leaveapplication"
        cur.execute(sql)
        data=cur.fetchall()
        for r in data:
            xa.append(r[0])
            xb.append(r[1])
            xc.append(r[2])
            xd.append(r[3])
            
        db.close()
    
    head=Label(t,text='LEAVEAPPLICATION NEVIGATE DATA',font=('impect',30 ,"bold",'underline'),fg='black',bg='orange')
    head.place(x=500,y=10)
    
    
    a=Label(t,text='Staffid:-',font=('arial black',20,"bold",'underline'),fg='black',bg='ORANGE')
    a.place(x=50,y=100)
    e1=Entry(t,width=20)
    e1.place(x=220,y=120)
    b=Label(t,text='Leaveid:-',font=('arial black',20,"bold",'underline'),fg='black',bg='ORANGE')
    b.place(x=50,y=200)
    e2=Entry(t,width=20)
    e2.place(x=220,y=220)
    c=Label(t,text='Month:-',font=('arial black',20,"bold",'underline'),fg='black',bg='ORANGE')
    c.place(x=600,y=100)
    e3=Entry(t,width=20)
    e3.place(x=950,y=120)
    d=Label(t,text='No of days:-',font=('arial black',20,"bold",'underline'),fg='black',bg='ORANGE')
    d.place(x=600,y=200)
    e4=Entry(t,width=20)
    e4.place(x=950,y=220)
    
    b1=Button(t,text='First',bd=5,width=20,fg='black',bg='ORANGE',font=('arial black',10,"bold",'italic'),command=firstdata)
    b1.place(x=50,y=350)
    b2=Button(t,text='Next',bd=5,width=20,fg='black',bg='ORANGE',font=('arial black',10,"bold",'italic'),command=nextdata)
    b2.place(x=350,y=350)
    b3=Button(t,text='previous',bd=5,width=20,fg='black',bg='ORANGE',font=('arial black',10,"bold",'italic'),command=prevdata)
    b3.place(x=650,y=350)
    b4=Button(t,text='Last',bd=5,width=20,fg='black',bg='ORANGE',font=('arial black',10,"bold",'italic'),command=lastdata)
    b4.place(x=950,y=350)
    b5=Button(t,text='Close',bd=5,width=20,fg='black',bg='white',font=('arial black',10,"bold",'italic'),command=close)
    b5.place(x=100,y=450)
    filldata()
    t.mainloop()