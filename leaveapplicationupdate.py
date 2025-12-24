import tkinter
import pymysql
from tkinter import*
from tkinter import ttk
from tkinter import messagebox
def showleaveapplicationupdate():
        
    import datetime
    t=tkinter.Tk()
    t.geometry('800x800')
    t.title('Update')
    
    l=Canvas(t,height=750,width=750,bg='orange')
    l.place(x=20,y=20)
    l=Canvas(t,bg='orange')
    l.pack(fill='both',expand=True)
    
    def close():
        t.destroy()
    
    def showmonth():
        d=datetime.datetime.now()
        s=d.month
        if s==1:
            e3.insert(0,"Jan")
        if s==2:
            e3.insert(0,"Feb")
        if s==3:
            e3.insert(0,"Mar")
        if s==4:
            e3.insert(0,"Apr") 
        if s==5:
            e3.insert(0,"May")
        if s==6:
            e3.insert(0,"Jun")
        if s==7:
            e3.insert(0,"Jul")
        if s==8:
            e3.insert(0,"Aug")
        if s==9:
            e3.insert(0,"Sept")
        if s==10:
            e3.insert(0,"Oct")
        if s==11:
            e3.insert(0,"Nov")
        if s==12:
            e3.insert(0,"Dec")     
    
    
    
    def filldata():
        db=pymysql.connect( host='localhost',user='root',password='root',database='epcs')
        cur=db.cursor()
        lt=[]
        sql="select staffid from leaveapplication"
        cur.execute(sql)
        data=cur.fetchall()
        for res in data:
            lt.append(res[0])
            e1['values']=lt
    
    
    def finddata():
        db=pymysql.connect(host='localhost',user='root',password='root',database='epcs')
        cur=db.cursor()
        xa=int(e1.get())
        sql="select leaveid,month,noofdays from leaveapplication where staffid=%d" %(xa)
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
        xb=int(e2.get())
        xc=e3.get()
        xd=int(e4.get())
        
        sql="update leaveapplication set leaveid='%d',month='%s',noofdays='%d' where staffid=%d" %(xb,xc,xd,xa)
        cur.execute(sql)
        db.commit()
        db.close()
        messagebox.showinfo('Hi','updatedone')
        e1.delete(0,100)
        e2.delete(0,100)
        e3.delete(0,100)
        e4.delete(0,100)
        
    head=Label(t,text='LEAVEAPPLICATION UPDATE DATA',font=('impect',30 ,"bold",'underline'),fg='black',bg='orange')
    head.place(x=500,y=10)
    
    
    a=Label(t,text='Staffid',font=('arial black',20,"bold",'underline'),fg='black',bg='orange')
    a.place(x=450,y=140)
    e1=ttk.Combobox(t)
    e1.place(x=650,y=150)
    filldata()
    b=Label(t,text='Leaveid',font=('arial black',20,"bold",'underline'),fg='black',bg='orange')
    b.place(x=100,y=350)
    e2=Entry(t,width=20)
    e2.place(x=100,y=450)
    
    c=Label(t,text='Month',font=('arial black',20,"bold",'underline'),fg='black',bg='orange')
    c.place(x=500,y=350)
    e3=Entry(t,width=20)
    e3.place(x=600,y=450)
    showmonth()
    d=Label(t,text='No of Days',font=('arial black',20,"bold",'underline'),fg='black',bg='orange')
    d.place(x=900,y=350)
    e4=Entry(t,width=20)
    e4.place(x=990,y=450)
    
    b1=Button(t,text='Find',bd=5,width=20,fg='black',bg='ORANGE',font=('arial black',15,"bold",'italic'),command=finddata)
    b1.place(x=600,y=220)
    b2=Button(t,text='update',bd=10,width=15,fg='black',bg='ORANGE',font=('arial black',15,"bold",'italic'),command=updatedata)
    b2.place(x=150,y=550)
    b2=Button(t,text='Close',bd=10,width=15,fg='black',bg='white',font=('arial black',15,"bold",'italic'),command=close)
    b2.place(x=450,y=550)
    t.mainloop()