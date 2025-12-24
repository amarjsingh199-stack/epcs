import tkinter
import pymysql
from tkinter import*
from tkinter import ttk
from tkinter import messagebox
def showsalarycalculationupdate():
        
    t=tkinter.Tk()
    t.geometry('800x800')
    t.title('Update')
    
    l=Canvas(t,height=750,width=750,bg='sky blue')
    l.place(x=20,y=20)
    l=Canvas(t,bg='sky blue')
    l.pack(fill='both',expand=True)
    
    def close():
        t.destroy()
    
    def filldata():
        db=pymysql.connect( host='localhost',user='root',password='root',database='epcs')
        cur=db.cursor()
        lt=[]
        sql="select staffid from salarycalculation"
        cur.execute(sql)
        data=cur.fetchall()
        for res in data:
            lt.append(res[0])
            e1['values']=lt
    
    def finddata():
        db=pymysql.connect(host='localhost',user='root',password='root',database='epcs')
        cur=db.cursor()
        xa=int(e1.get())
        sql="select month, noofpresent,amounttobepaid from salarycalculation where staffid=%d" %(xa)
        cur.execute(sql)
        data=cur.fetchone()
        e2.delete(0,100)
        e3.delete(0,100)
        e4.delete(0,100)
        
        
        e2.insert(0,data[0])
        e3.insert(0,data[1])
        e4.insert(0,data[2])
        
        db.close()
    def updatedata():
        db=pymysql.connect(host='localhost',user='root',password='root',database='epcs')
        cur=db.cursor()
        xa=int(e1.get())
        xb=e2.get()
        xc=int(e3.get())
        xd=int(e4.get())
        
        sql="update salarycalculation set month='%s', noofpresent='%d',amounttobepaid='%d' where staffid=%d" %(xb,xc,xd,xa)
        cur.execute(sql)
        db.commit()
        db.close()
        messagebox.showinfo('Hi','updatedone')
        e1.delete(0,100)
        e2.delete(0,100)
        e3.delete(0,100)
        e4.delete(0,100)
    
    head=Label(t,text='SALARY CALCULATE UPDATE DATA',font=('impect',30 ,"bold",'underline'),fg='black',bg='sky blue')
    head.place(x=450,y=10) 
    
    
    a=Label(t,text='Staffid:-',font=('arial black',20,"bold",'underline'),fg='black',bg='sky blue')
    a.place(x=450,y=140)
    e1=ttk.Combobox(t)
    e1.place(x=650,y=150)
    filldata()
    
    b=Label(t,text='Month:-',font=('arial black',20,"bold",'underline'),fg='black',bg='sky blue')
    b.place(x=100,y=350)
    e2=Entry(t,width=20)
    e2.place(x=100,y=450)
    c=Label(t,text='No of Present:-',font=('arial black',20,"bold",'underline'),fg='black',bg='sky blue')
    c.place(x=500,y=350)
    e3=Entry(t,width=20)
    e3.place(x=600,y=450)
    d=Label(t,text='Amount To Be Paid:-',font=('arial black',20,"bold",'underline'),fg='black',bg='sky blue')
    d.place(x=900,y=350)
    e4=Entry(t,width=20)
    e4.place(x=990,y=450)
    
    b1=Button(t,text='Find',bd=5,width=20,fg='black',bg='sky blue',font=('arial black',15,"bold",'italic'),command=finddata)
    b1.place(x=600,y=220)
    b2=Button(t,text='update',bd=10,width=15,fg='black',bg='sky blue',font=('arial black',15,"bold",'italic'),command=updatedata)
    b2.place(x=100,y=550)
    b3=Button(t,text='Close',bd=10,width=15,fg='black',bg='white',font=('arial black',15,"bold",'italic'),command=close)
    b3.place(x=450,y=550)
    t.mainloop()