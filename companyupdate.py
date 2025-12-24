import tkinter
import pymysql
from tkinter import*
from tkinter import ttk
from tkinter import messagebox
def showcompanyupdate():
        
    t=tkinter.Tk()
    t.geometry('800x800')
    t.title('Update')
    
    d=Canvas(t,height=750,width=750,bg='Light green')
    d.place(x=20,y=20)
    d=Canvas(t,bg='Light green')
    d.pack(fill='both',expand=True)
    
    def close():
        t.destroy()
    
    
    def filldata():
        db=pymysql.connect( host='localhost',user='root',password='root',database='epcs')
        cur=db.cursor()
        lt=[]
        sql="select compid from companydata"
        cur.execute(sql)
        data=cur.fetchall()
        for res in data:
            lt.append(res[0])
            e1['values']=lt
    
    
    def finddata():
        db=pymysql.connect(host='localhost',user='root',password='root',database='epcs')
        cur=db.cursor()
        xa=int(e1.get())
        sql="select cname,address,phone,Emailid,regno from companydata where compid=%d" %(xa)
        cur.execute(sql)
        data=cur.fetchone()
        e2.delete(0,100)
        e3.delete(0,100)
        e4.delete(0,100)
        e5.delete(0,100)
        e6.delete(0,100)
        e2.insert(0,data[0])
        e3.insert(0,data[1])
        e4.insert(0,data[2])
        e5.insert(0,data[3])
        e6.insert(0,data[4])
        db.close()
    def updatedata():
        db=pymysql.connect(host='localhost',user='root',password='root',database='epcs')
        cur=db.cursor()
        xa=int(e1.get())
        xb=e2.get()
        xc=e3.get()
        xd=e4.get()
        xe=e5.get()
        xf=int(e6.get())
        sql="update companydata set cname='%s',address='%s',phone=%s,Emailid='%s',regno='%d' where compid=%d" %(xb,xc,xd,xe,xf,xa)
        cur.execute(sql)
        db.commit()
        db.close()
        messagebox.showinfo('Hi','updatedone')
        e1.delete(0,100)
        e2.delete(0,100)
        e3.delete(0,100)
        e4.delete(0,100)
        e5.delete(0,100)
        e6.delete(0,100)
    
    
    head=Label(t,text='COMPANY UPDATE DATA',font=('algerian',35 ,"bold",'underline','italic'),fg='indigo',bg='light green')
    head.place(x=500,y=10) 
    
    
    a=Label(t,text='Compid',font=('arial black',30,"bold",'underline','italic'),fg='black',bg='light green')
    a.place(x=550,y=150)
    e1=ttk.Combobox(t)
    e1.place(x=800,y=180)
    filldata()
    b1=Button(t,text='Find',bd=10,width=20,bg='light green',font=('arial black',15,"bold",'italic'),command=finddata)
    b1.place(x=600,y=280)
    b=Label(t,text='Cname',font=('arial black',30,"bold",'underline','italic'),fg='black',bg='light green')
    b.place(x=50,y=400)
    e2=Entry(t,width=20)
    e2.place(x=400,y=420)
    c=Label(t,text='Address',font=('arial black',30,"bold",'underline','italic'),fg='black',bg='light green')
    c.place(x=50,y=500)
    e3=Entry(t,width=20)
    e3.place(x=400,y=520)
    d=Label(t,text='Phone',font=('arial black',30,"bold",'underline','italic'),fg='black',bg='light green')
    d.place(x=50,y=600)
    e4=Entry(t,width=20)
    e4.place(x=400,y=620)
    f=Label(t,text='Email',font=('arial black',30,"bold",'underline','italic'),fg='black',bg='light green')
    f.place(x=700,y=400)
    e5=Entry(t,width=20)
    e5.place(x=900,y=420)
    g=Label(t,text='Regno',font=('arial black',30,"bold",'underline','italic'),fg='black',bg='light green')
    g.place(x=700,y=500)
    e6=Entry(t,width=20)
    e6.place(x=900,y=520)
    b2=Button(t,text='update',bd=15,width=15,bg='light green',font=('arial black',15,"bold",'italic'),command=updatedata)
    b2.place(x=600,y=680)
    b3=Button(t,text='Close',bd=15,width=15,bg='light green',font=('arial black',15,"bold",'italic'),command=close)
    b3.place(x=900,y=680)
    t.mainloop()