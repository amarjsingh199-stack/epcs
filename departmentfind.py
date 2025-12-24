import tkinter
import pymysql
from tkinter import*
from tkinter import ttk
from tkinter import messagebox
def showdepartmentfind():
        
    t=tkinter.Tk()
    t.geometry('800x800')
    t.title('Find')
    
    l=Canvas(t,height=750,width=750,bg='green')
    l.place(x=20,y=20)
    l=Canvas(t,bg='green')
    l.pack(fill='both',expand=True)
    
    
    def close():
        t.destroy()
    
    
    def filldata():
        db=pymysql.connect( host='localhost',user='root',password='root',database='epcs')
        cur=db.cursor()
        lt=[]
        sql="select deptid from department"
        cur.execute(sql)
        data=cur.fetchall()
        for res in data:
            lt.append(res[0])
            e1['values']=lt
    
    
    def finddata():
        db=pymysql.connect(host='localhost',user='root',password='root',database='epcs')
        cur=db.cursor()
        xa=int(e1.get())
        sql="select dname,hodname,hodmailid,specialremarks from department where deptid=%d" %(xa)
        cur.execute(sql)
        data=cur.fetchone()
        e2.delete(0,100)
        e3.delete(0,100)
        e4.delete(0,100)
        e5.delete(0,100)
        
        e2.insert(0,data[0])
        e3.insert(0,data[1])
        e4.insert(0,data[2])
        e5.insert(0,data[3])
        
        db.close()
    
    head=Label(t,text='DEPARTMENT FIND DATA',font=('algerian',35 ,"bold",'underline','italic'),fg='white',bg='green')
    head.place(x=500,y=10) 
    
    
    
    a=Label(t,text='Deptid',font=('arial black',25,"bold",'underline','italic'),fg='black',bg='green')
    a.place(x=550,y=150)
    e1=ttk.Combobox(t)
    e1.place(x=730,y=170)
    filldata()
    b=Label(t,text='Department name',font=('arial black',20,"bold",'underline','italic'),fg='black',bg='green')
    b.place(x=50,y=450)
    e2=Entry(t,width=20)
    e2.place(x=450,y=470)
    c=Label(t,text='HOD Name',font=('arial black',20,"bold",'underline','italic'),fg='black',bg='green')
    c.place(x=50,y=550)
    e3=Entry(t,width=20)
    e3.place(x=450,y=570)
    d=Label(t,text='HOD Emailid',font=('arial black',20,"bold",'underline','italic'),fg='black',bg='green')
    d.place(x=650,y=450)
    e4=Entry(t,width=20)
    e4.place(x=950,y=470)
    f=Label(t,text='Specialmark',font=('arial black',20,"bold",'underline','italic'),fg='black',bg='green')
    f.place(x=650,y=550)
    e5=Entry(t,width=20)
    e5.place(x=950,y=570)
    b1=Button(t,text='Find',bd=10,width=20,fg='white',bg='green',font=('arial black',20,"bold",'italic'),command=finddata)
    b1.place(x=600,y=280)
    b2=Button(t,text='Close',bd=5,width=10,fg='black',bg='white',font=('arial black',20,"bold",'italic'),command=close)
    b2.place(x=400,y=680)
    t.mainloop()
