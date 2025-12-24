import tkinter
import pymysql
from tkinter import*
from tkinter import ttk
from tkinter import messagebox
def showcompanynevigate():
        
    t=tkinter.Tk()
    t.geometry('800x800')
    t.title('Nevigate')
    
    d=Canvas(t,height=750,width=750,bg='Light green')
    d.place(x=20,y=20)
    d=Canvas(t,bg='light green')
    d.pack(fill='both',expand=True)
    
    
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
        sql="select * from companydata"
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
    
    head=Label(t,text='COMPANY NEVIGATE',font=('algerian',35 ,"bold",'underline','italic'),fg='indigo',bg='light green')
    head.place(x=500,y=10) 
    
    
    
    a=Label(t,text='Compid',font=('arial black',25,"bold",'underline','italic'),fg='black',bg='light green')
    a.place(x=50,y=100)
    e1=ttk.Combobox(t)
    e1.place(x=300,y=120)
    filldata()
    b=Label(t,text='Cname',font=('arial black',25,"bold",'underline','italic'),fg='black',bg='light green')
    b.place(x=50,y=200)
    e2=Entry(t,width=20)
    e2.place(x=300,y=220)
    c=Label(t,text='Address',font=('arial black',25,"bold",'underline','italic'),fg='black',bg='light green')
    c.place(x=50,y=300)
    e3=Entry(t,width=20)
    e3.place(x=300,y=320)
    d=Label(t,text='Phone',font=('arial black',25,"bold",'underline','italic'),fg='black',bg='light green')
    d.place(x=700,y=100)
    e4=Entry(t,width=20)
    e4.place(x=900,y=120)
    f=Label(t,text='Emailid',font=('arial black',25,"bold",'underline','italic'),fg='black',bg='light green')
    f.place(x=700,y=200)
    e5=Entry(t,width=50)
    e5.place(x=900,y=220)
    g=Label(t,text='Regno',font=('arial black',25,"bold",'underline','italic'),fg='black',bg='light green')
    g.place(x=700,y=300)
    e6=Entry(t,width=20)
    e6.place(x=900,y=320)
    b1=Button(t,text='First',bd=10,width=20,bg='light green',font=('arial black',10,"bold",'italic'),command=firstdata)
    b1.place(x=70,y=400)
    b2=Button(t,text='Next',bd=10,width=20,bg='light green',font=('arial black',10,"bold",'italic'),command=nextdata)
    b2.place(x=350,y=400)
    b3=Button(t,text='previous',bd=10,width=20,bg='light green',font=('arial black',10,"bold",'italic'),command=prevdata)
    b3.place(x=600,y=400)
    b4=Button(t,text='Last',bd=10,width=20,bg='light green',font=('arial black',10,"bold",'italic'),command=lastdata)
    b4.place(x=850,y=400)
    filldata()
    b4=Button(t,text='Close',bd=10,width=20,bg='white',font=('arial black',10,"bold",'italic'),command=close)
    b4.place(x=550,y=500)
    t.mainloop()