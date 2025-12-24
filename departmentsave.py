import tkinter
import pymysql
from tkinter import*
from tkinter import ttk
from tkinter import messagebox
def showdepartmentsave():
    
    t=tkinter.Tk()
    t.geometry('800x800')
    t.title('Save')
    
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
    
    def checkdata():
        db=pymysql.connect(host='localhost',user='root',password='root',database='epcs')
        cur=db.cursor()
        xa=int(e1.get())
        sql="select count(*) from department where deptid=%d" %(xa)
        cur.execute(sql)
        data=cur.fetchone()
        if data[0]==0:
            mes.config(fg='RED')
            mes.config(text='ok allowed')
        else:
            mes.config(fg='WHITE')
            mes.config(text='Not Allowed')
        db.close() 
    
    
    def savedata():
        db=pymysql.connect(host='localhost',user='root',password='root',database='epcs')
        cur=db.cursor()
        
        xa=int(e1.get())
        xb=e2.get()
        xc=e3.get()
        xd=e4.get()
        xe=e5.get()
        sql="insert into department values('%d','%s','%s','%s','%s')" %(xa,xb,xc,xd,xe)
        cur.execute(sql)    
        db.commit()
        messagebox.showinfo('Hi','saved')
        db.close()
        e1.delete(0,100)    
        e2.delete(0,100)
        e3.delete(0,100)
        e4.delete(0,100)
        e5.delete(0,100)
        db.close()
        
    head=Label(t,text='DEPARTMENT Save Data',font=('algerian',30 ,"bold",'underline','italic'),fg='white',bg='green')
    head.place(x=500,y=10)    
        
        
    mes=Label(t,text='',bg='green',font=('algerian',30,'underline','italic',"bold"))
    mes.place(x=900,y=500)
    a=Label(t,text='Deptid',font=('arial black',20,"bold",'underline','italic'),fg='black',bg='green')
    a.place(x=50,y=100)
    e1=ttk.Combobox(t)
    e1.place(x=300,y=120)
    filldata()
    b=Label(t,text='Dept Name',font=('arial black',20,"bold",'underline','italic'),fg='black',bg='green')
    b.place(x=50,y=200)
    e2=Entry(t,width=20)
    e2.place(x=300,y=220)
    c=Label(t,text='HOD Name',font=('arial black',20,"bold",'underline','italic'),fg='black',bg='green')
    c.place(x=50,y=300)
    e3=Entry(t,width=30)
    e3.place(x=300,y=320)
    d=Label(t,text='HOD Emailid',font=('arial black',20,"bold",'underline','italic'),fg='black',bg='green')
    d.place(x=700,y=100)
    e4=Entry(t,width=20)
    e4.place(x=950,y=120)
    f=Label(t,text='Special Remark',font=('arial black',20,"bold",'underline','italic'),fg='black',bg='green')
    f.place(x=700,y=200)
    e5=Entry(t,width=40)
    e5.place(x=950,y=220)
    b1=Button(t,text='Check',font=('arial black',10,"bold",'italic'),bd=10,width=15,fg='white',bg='green',command=checkdata)
    b1.place(x=400,y=400)
    b2=Button(t,text='Save',font=('arial black',10,"bold",'italic'),bd=10,width=15,fg='white',bg='green',command=savedata)
    b2.place(x=200,y=400)
    b2=Button(t,text='Close',font=('arial black',10,"bold",'italic'),bd=10,width=15,fg='black',bg='white',command=close)
    b2.place(x=600,y=400)
    t.mainloop()