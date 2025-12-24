import tkinter
import pymysql
from tkinter import*
from tkinter import ttk
from tkinter import messagebox
def showleaveinfonevigate():
        
    t=tkinter.Tk()
    t.geometry('800x800')
    t.title('Nevigate')
    
    l=Canvas(t,height=750,width=750,bg='VIOLET')
    l.place(x=20,y=20)
    l=Canvas(t,bg='VIOLET')
    l.pack(fill='both',expand=True)
    
    xa=[]
    xb=[]
    xc=[]
    
    
    
    i=0
    def firstdata():
        global i
        i=0  
        e1.delete(0,100)
        e2.delete(0,100)
        e3.delete(0,100)
        
        
        e1.insert(0,xa[i])
        e2.insert(0,xb[i])
        e3.insert(0,xc[i])
       
        
    def nextdata():
        global i
        i=i+1  
        e1.delete(0,100)
        e2.delete(0,100)
        e3.delete(0,100)
        
        
        e1.insert(0,xa[i])
        e2.insert(0,xb[i])
        e3.insert(0,xc[i])
       
        
        
    def prevdata():
        global i
        i=i-1  
        e1.delete(0,100)
        e2.delete(0,100)
        e3.delete(0,100)
        
        
        e1.insert(0,xa[i])
        e2.insert(0,xb[i])
        e3.insert(0,xc[i])
        
        
       
    def lastdata():
        global i
        i=len(xa)-1 
        e1.delete(0,100)
        e2.delete(0,100)
        e3.delete(0,100)
       
        
        e1.insert(0,xa[i])
        e2.insert(0,xb[i])
        e3.insert(0,xc[i])
        
    def close():
        t.destroy()
    
    
            
    def filldata():
        db=pymysql.connect(host='localhost',user='root',password='root',database='epcs')
        cur=db.cursor()
        sql="select * from leaveinfo"
        cur.execute(sql)
        data=cur.fetchall()
        for r in data:
            xa.append(r[0])
            xb.append(r[1])
            xc.append(r[2])
            
            
        db.close()
    
    head=Label(t,text='LEAVEINFO NEVIGATE DATA',font=('impect',30 ,"bold",'underline'),fg='black',bg='violet')
    head.place(x=500,y=10)
    
    
    a=Label(t,text='Leaveid:-',font=('arial black',20,"bold",'underline'),fg='black',bg='violet')
    a.place(x=50,y=100)
    e1=Entry(t,width=20)
    e1.place(x=270,y=110)
    
    b=Label(t,text='Leavename :-',font=('arial black',20,"bold",'underline'),fg='black',bg='violet')
    b.place(x=50,y=250)
    e2=Entry(t,width=20)
    e2.place(x=270,y=250)
    c=Label(t,text='Remark :-',font=('arial black',20,"bold",'underline'),fg='black',bg='violet')
    c.place(x=50,y=350)
    e3=Entry(t,width=20)
    e3.place(x=270,y=360)
    b1=Button(t,text='First',bd=10,width=25,fg='black',bg='violet',font=('arial black',10,"bold",'italic'),command=firstdata)
    b1.place(x=50,y=450)
    b2=Button(t,text='Next',bd=10,width=25,fg='black',bg='violet',font=('arial black',10,"bold",'italic'),command=nextdata)
    b2.place(x=350,y=450)
    b3=Button(t,text='previous',bd=10,width=25,fg='black',bg='violet',font=('arial black',10,"bold",'italic'),command=prevdata)
    b3.place(x=650,y=450)
    b4=Button(t,text='Last',bd=10,width=25,fg='black',bg='violet',font=('arial black',10,"bold",'italic'),command=lastdata)
    b4.place(x=950,y=450)
    b5=Button(t,text='Close',bd=10,width=25,fg='black',bg='white',font=('arial black',10,"bold",'italic'),command=close)
    b5.place(x=50,y=550)
    filldata()
    t.mainloop()