import tkinter
import pymysql
from tkinter import*
from tkinter import ttk
from tkinter import messagebox
def showleaveinfoupdate():
        
    t=tkinter.Tk()
    t.geometry('800x800')
    t.title('Update')
    
    l=Canvas(t,height=750,width=750,bg='violet')
    l.place(x=20,y=20)
    l=Canvas(t,bg='violet')
    l.pack(fill='both',expand=True)
    
    def close():
        t.destroy()
    
    def filldata():
        db=pymysql.connect( host='localhost',user='root',password='root',database='epcs')
        cur=db.cursor()
        lt=[]
        sql="select leaveid from leaveinfo"
        cur.execute(sql)
        data=cur.fetchall()
        for res in data:
            lt.append(res[0])
            e1['values']=lt
    
    
    def finddata():
        db=pymysql.connect(host='localhost',user='root',password='root',database='epcs')
        cur=db.cursor()
        xa=int(e1.get())
        sql="select leavename,Remark from leaveinfo where leaveid=%d" %(xa)
        cur.execute(sql)
        data=cur.fetchone()
        e2.delete(0,100)
        e3.delete(0,100)
        
        
        e2.insert(0,data[0])
        e3.insert(0,data[1])
        
        
        db.close()
    def updatedata():
        db=pymysql.connect(host='localhost',user='root',password='root',database='epcs')
        cur=db.cursor()
        xa=int(e1.get())
        xb=e2.get()
        xc=e3.get()
        
        
        sql="update leaveinfo set leavename='%s',Remark='%s' where leaveid=%d" %(xb,xc,xa)
        cur.execute(sql)
        db.commit()
        db.close()
        messagebox.showinfo('Hi','updatedone')
        e1.delete(0,100)
        e2.delete(0,100)
        e3.delete(0,100)
        
    
    head=Label(t,text='LEAVEINFO UPDATE DATA',font=('impect',30 ,"bold",'underline'),fg='black',bg='violet')
    head.place(x=500,y=10)
    
        
    a=Label(t,text='Leaveid :-',font=('arial black',20,"bold",'underline'),fg='black',bg='violet')
    a.place(x=50,y=100)
    e1=ttk.Combobox(t)
    e1.place(x=270,y=110)
    filldata()
    
    
    b=Label(t,text='Leavename :-',font=('arial black',20,"bold",'underline'),fg='black',bg='violet')
    b.place(x=50,y=250)
    e2=Entry(t,width=20)
    e2.place(x=270,y=260)
    c=Label(t,text='Remark :-',font=('arial black',20,"bold",'underline'),fg='black',bg='violet')
    c.place(x=50,y=400)
    e3=Entry(t,width=20)
    e3.place(x=270,y=410)
    
    b1=Button(t,text='Find',bd=10,width=15,fg='black',bg='violet',font=('arial black',10,"bold",'italic'),command=finddata)
    b1.place(x=600,y=150)
    b2=Button(t,text='update',bd=10,width=25,fg='black',bg='violet',font=('arial black',10,"bold",'italic'),command=updatedata)
    b2.place(x=50,y=500)
    b3=Button(t,text='Close',bd=10,width=15,fg='black',bg='white',font=('arial black',10,"bold",'italic'),command=close)
    b3.place(x=600,y=350)
    t.mainloop()