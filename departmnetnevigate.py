import tkinter
import pymysql
from tkinter import*
from tkinter import ttk
from tkinter import messagebox
def showdepartmnetnevigate():
        
    t=tkinter.Tk()
    t.geometry('800x800')
    t.title('Nevigate')
    
    l=Canvas(t,height=750,width=750,bg='green')
    l.place(x=20,y=20)
    l=Canvas(t,bg='green')
    l.pack(fill='both',expand=True)
    
    
    def close():
        t.destroy()
    
    
    xa=[]
    xb=[]
    xc=[]
    xd=[]
    xe=[]
    
    i=0
    def firstdata():
        global i
        i=0  
        e1.delete(0,100)
        e2.delete(0,100)
        e3.delete(0,100)
        e4.delete(0,100)
        e5.delete(0,100)
        
        e1.insert(0,xa[i])
        e2.insert(0,xb[i])
        e3.insert(0,xc[i])
        e4.insert(0,xd[i])
        e5.insert(0,xe[i])
        
        
    def nextdata():
        global i
        i=i+1  
        e1.delete(0,100)
        e2.delete(0,100)
        e3.delete(0,100)
        e4.delete(0,100)
        e5.delete(0,100)
        e1.insert(0,xa[i])
        e2.insert(0,xb[i])
        e3.insert(0,xc[i])
        e4.insert(0,xd[i])
        e5.insert(0,xe[i])
        
    def prevdata():
        global i
        i=i-1  
        e1.delete(0,100)
        e2.delete(0,100)
        e3.delete(0,100)
        e4.delete(0,100)
        e5.delete(0,100)
        e1.insert(0,xa[i])
        e2.insert(0,xb[i])
        e3.insert(0,xc[i])
        e4.insert(0,xd[i])
        e5.insert(0,xe[i])
       
    def lastdata():
        global i
        i=len(xa)-1 
        e1.delete(0,100)
        e2.delete(0,100)
        e3.delete(0,100)
        e4.delete(0,100)
        e5.delete(0,100)
        e1.insert(0,xa[i])
        e2.insert(0,xb[i])
        e3.insert(0,xc[i])
        e4.insert(0,xd[i])
        e5.insert(0,xe[i])
            
    def filldata():
        db=pymysql.connect(host='localhost',user='root',password='root',database='epcs')
        cur=db.cursor()
        sql="select * from department"
        cur.execute(sql)
        data=cur.fetchall()
        for r in data:
            xa.append(r[0])
            xb.append(r[1])
            xc.append(r[2])
            xd.append(r[3])
            xe.append(r[4])
        db.close()
    
    head=Label(t,text='DEPARTMENT NEVIGATE DATA',font=('algerian',35 ,"bold",'underline','italic'),fg='white',bg='green')
    head.place(x=500,y=10)
    
    
    
    a=Label(t,text='Deptid',font=('arial black',20,"bold",'underline','italic'),fg='black',bg='green')
    a.place(x=50,y=100)
    e1=ttk.Combobox(t)
    e1.place(x=300,y=120)
    b=Label(t,text='Dept Name',font=('arial black',20,"bold",'underline','italic'),fg='black',bg='green')
    b.place(x=50,y=200)
    e2=Entry(t,width=20)
    e2.place(x=300,y=220)
    c=Label(t,text='HOD Name',font=('arial black',20,"bold",'underline','italic'),fg='black',bg='green')
    c.place(x=50,y=300)
    e3=Entry(t,width=20)
    e3.place(x=300,y=320)
    d=Label(t,text='HOD Emailid',font=('arial black',20,"bold",'underline','italic'),fg='black',bg='green')
    d.place(x=700,y=100)
    e4=Entry(t,width=20)
    e4.place(x=950,y=120)
    f=Label(t,text='Special Remark',font=('arial black',20,"bold",'underline','italic'),fg='black',bg='green')
    f.place(x=700,y=200)
    e5=Entry(t,width=40)
    e5.place(x=950,y=220)
    
    b1=Button(t,text='First',bd=10,width=20,fg='white',bg='green',font=('arial black',10,"bold",'italic'),command=firstdata)
    b1.place(x=70,y=400)
    b2=Button(t,text='Next',bd=10,width=20,fg='white',bg='green',font=('arial black',10,"bold",'italic'),command=nextdata)
    b2.place(x=350,y=400)
    b3=Button(t,text='previous',bd=10,width=20,fg='white',bg='green',font=('arial black',10,"bold",'italic'),command=prevdata)
    b3.place(x=600,y=400)
    b4=Button(t,text='Last',bd=10,width=20,fg='white',bg='green',font=('arial black',10,"bold",'italic'),command=lastdata)
    b4.place(x=850,y=400)
    filldata()
    b5=Button(t,text='Close',bd=10,width=20,fg='black',bg='white',font=('arial black',10,"bold",'italic'),command=close)
    b5.place(x=300,y=500)
    t.mainloop()