import tkinter
import pymysql
from tkinter import*
from tkinter import ttk
from tkinter import messagebox
def showstaffsalarybreakupnevigate():
        
            
    t=tkinter.Tk()
    t.geometry('800x800')
    t.title('Nevigate')
    
    l=Canvas(t,height=750,width=750,bg='Red')
    l.place(x=20,y=20)
    l=Canvas(t,bg='Red')
    l.pack(fill='both',expand=True)
    
    def close():
        t.destroy()
    
    xa=[]
    xb=[]
    xc=[]
    xd=[]
    xe=[]
    xf=[]
    
    
    
    i=0
    def firstdata():
        global i
        i=0  
        e1.delete(0,100)
        e2.delete(0,100)
        e3.delete(0,100)
        e4.delete(0,100)
        e5.delete(0,100)
        e6.delete(0,100)
        
        
        e1.insert(0,xa[i])
        e2.insert(0,xb[i])
        e3.insert(0,xc[i])
        e4.insert(0,xd[i])
        e5.insert(0,xe[i])
        e6.insert(0,xf[i])
        
        
        
    def nextdata():
        global i
        i=i+1  
        e1.delete(0,100)
        e2.delete(0,100)
        e3.delete(0,100)
        e4.delete(0,100)
        e5.delete(0,100)
        e6.delete(0,100)
        
        e1.insert(0,xa[i])
        e2.insert(0,xb[i])
        e3.insert(0,xc[i])
        e4.insert(0,xd[i])
        e5.insert(0,xe[i])
        e6.insert(0,xf[i])
        
        
    def prevdata():
        global i
        i=i-1  
        e1.delete(0,100)
        e2.delete(0,100)
        e3.delete(0,100)
        e4.delete(0,100)
        e5.delete(0,100)
        e6.delete(0,100)
        
        
        e1.insert(0,xa[i])
        e2.insert(0,xb[i])
        e3.insert(0,xc[i])
        e4.insert(0,xd[i])
        e5.insert(0,xe[i])
        e6.insert(0,xf[i])
        
        
       
    def lastdata():
        global i
        i=len(xa)-1 
        e1.delete(0,100)
        e2.delete(0,100)
        e3.delete(0,100)
        e4.delete(0,100)
        e5.delete(0,100)
        e6.delete(0,100)
        
        
        e1.insert(0,xa[i])
        e2.insert(0,xb[i])
        e3.insert(0,xc[i])
        e4.insert(0,xd[i])
        e5.insert(0,xe[i])
        e6.insert(0,xf[i])
        
        
            
    def filldata():
        db=pymysql.connect(host='localhost',user='root',password='root',database='epcs')
        cur=db.cursor()
        sql="select * from staffsalarybreakup"
        cur.execute(sql)
        data=cur.fetchall()
        for r in data:
            xa.append(r[0])
            xb.append(r[1])
            xc.append(r[2])
            xd.append(r[3])
            xe.append(r[4])
            xf.append(r[5])
            
            
        db.close()
    
    head=Label(t,text='SALARY BREAKUP NEVIGATE',font=('comic sans ms',30 ,"bold",'underline','italic'),fg='white',bg='red')
    head.place(x=500,y=10) 
    
    
    a=Label(t,text='Staffid',font=('arial black',20,"bold",'underline'),fg='black',bg='red')
    a.place(x=450,y=140)
    e1=Entry(t,width=20)
    e1.place(x=650,y=150)
    b=Label(t,text='CTC:-',font=('arial black',20,"bold",'underline'),fg='black',bg='red')
    b.place(x=50,y=300)
    e2=Entry(t,width=20)
    e2.place(x=150,y=320)
    c=Label(t,text='Basic:-',font=('arial black',20,"bold",'underline'),fg='black',bg='red')
    c.place(x=50,y=400)
    e3=Entry(t,width=20)
    e3.place(x=150,y=420)
    d=Label(t,text='PF:-',font=('arial black',20,"bold",'underline'),fg='black',bg='red')
    d.place(x=50,y=500)
    e4=Entry(t,width=20)
    e4.place(x=150,y=520)
    f=Label(t,text='Allowance:-',font=('arial black',20,"bold",'underline'),fg='black',bg='red')
    f.place(x=650,y=300)
    e5=Entry(t,width=20)
    e5.place(x=850,y=320)
    g=Label(t,text='permonth:-',font=('arial black',20,"bold",'underline'),fg='black',bg='red')
    g.place(x=650,y=400)
    e6=Entry(t,width=20)
    e6.place(x=850,y=420) 
    b1=Button(t,text='First',bd=5,width=20,fg='white',bg='RED',font=('arial black',10,"bold",'italic'),command=firstdata)
    b1.place(x=70,y=600)
    b2=Button(t,text='Next',bd=5,width=20,fg='white',bg='RED',font=('arial black',10,"bold",'italic'),command=nextdata)
    b2.place(x=350,y=600)
    b3=Button(t,text='previous',bd=5,width=20,fg='white',bg='RED',font=('arial black',10,"bold",'italic'),command=prevdata)
    b3.place(x=600,y=600)
    b4=Button(t,text='Last',bd=5,width=20,fg='white',bg='RED',font=('arial black',10,"bold",'italic'),command=lastdata)
    b4.place(x=850,y=600)
    b1=Button(t,text='Close',bd=5,width=20,fg='black',bg='white',font=('arial black',10,"bold",'italic'),command=close)
    b1.place(x=70,y=700)
    filldata()
    
    t.mainloop()