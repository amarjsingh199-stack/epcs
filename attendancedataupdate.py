import tkinter
import pymysql
from tkinter import*
from tkinter import ttk
from tkinter import messagebox
def showattandanceupdate():
        
    t=tkinter.Tk()
    t.geometry('800x800')
    t.title('Update')
    
    l=Canvas(t,height=750,width=750,bg='pink')
    l.place(x=20,y=20)
    l=Canvas(t,bg='pink')
    l.pack(fill='both',expand=True)
    
    def close():
        t.destroy()
    
    def filldata():
        db=pymysql.connect( host='localhost',user='root',password='root',database='epcs')
        cur=db.cursor()
        lt=[]
        sql="select staffid from attendancedata"
        cur.execute(sql)
        data=cur.fetchall()
        for res in data:
            lt.append(res[0])
            e1['values']=lt
    
    
    def finddata():
        db=pymysql.connect(host='localhost',user='root',password='root',database='epcs')
        cur=db.cursor()
        xa=int(e1.get())
        sql="select dateofpresent,month,status from attendancedata where staffid=%d" %(xa)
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
        xc=e3.get()
        xd=int(e4.get())
        
        sql="update attendancedata set dateofpresent='%s',month='%s',status='%d' where staffid=%d" %(xb,xc,xd,xa)
        cur.execute(sql)
        db.commit()
        db.close()
        messagebox.showinfo('Hi','updatedone')
        e1.delete(0,100)
        e2.delete(0,100)
        e3.delete(0,100)
        e4.delete(0,100)
        
    head=Label(t,text='ATTENDANCE UPDATE DATA',font=('impect',30 ,"bold",'underline'),fg='GRAY',bg='PINK')
    head.place(x=500,y=10) 
    
    a=Label(t,text='Staffid:-',font=('arial black',20,"bold",'underline'),fg='black',bg='PINK')
    a.place(x=500,y=140)
    e1=ttk.Combobox(t)
    e1.place(x=650,y=150)
    filldata()
    
    b=Label(t,text='Data of Present:-',font=('arial black',20,"bold",'underline'),fg='black',bg='PINK')
    b.place(x=100,y=350)
    e2=Entry(t,width=20)
    e2.place(x=100,y=450)
    c=Label(t,text='Month:-',font=('arial black',20,"bold",'underline'),fg='black',bg='PINK')
    c.place(x=500,y=350)
    e3=Entry(t,width=20)
    e3.place(x=600,y=450)
    d=Label(t,text='Status:-',font=('arial black',20,"bold",'underline'),fg='black',bg='PINK')
    d.place(x=900,y=350)
    e4=Entry(t,width=20)
    e4.place(x=990,y=450)
    
    b1=Button(t,text='Find',bd=5,width=20,fg='BLACK',bg='PINK',font=('arial black',15,"bold",'italic'),command=finddata)
    b1.place(x=600,y=220)
    b2=Button(t,text='update',bd=5,width=20,fg='BLACK',bg='PINK',font=('arial black',15,"bold",'italic'),command=updatedata)
    b2.place(x=150,y=600)
    b2=Button(t,text='Close',bd=5,width=15,fg='BLACK',bg='white',font=('arial black',15,"bold",'italic'),command=close)
    b2.place(x=550,y=600)
    t.mainloop()