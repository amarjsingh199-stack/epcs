import tkinter
import pymysql
from tkinter import*
from tkinter import ttk
from tkinter import messagebox

def showstaffupdate():
        
            
    t=tkinter.Tk()
    t.geometry('800x800')
    t.title('Update')
    
    l=Canvas(t,height=750,width=750,bg='coral')
    l.place(x=20,y=20)
    l=Canvas(t,bg='coral')
    l.pack(fill='both',expand=True)
    
    def close():
        t.destroy()
    
    
    def filldata():
        db=pymysql.connect( host='localhost',user='root',password='root',database='epcs')
        cur=db.cursor()
        lt=[]
        sql="select staffid from staff"
        cur.execute(sql)
        data=cur.fetchall()
        for res in data:
            lt.append(res[0])
            e1['values']=lt
    
    
    def finddata():
        db=pymysql.connect(host='localhost',user='root',password='root',database='epcs')
        cur=db.cursor()
        xa=int(e1.get())
        sql="select sname,address,phone,emailid,deptid,dateofjoin,ctc,Remark from staff where staffid=%d" %(xa)
        cur.execute(sql)
        data=cur.fetchone()
        e2.delete(0,100)
        e3.delete(0,100)
        e4.delete(0,100)
        e5.delete(0,100)
        e6.delete(0,100)
        e7.delete(0,100)
        e8.delete(0,100)
        e9.delete(0,100)
        
        e2.insert(0,data[0])
        e3.insert(0,data[1])
        e4.insert(0,data[2])
        e5.insert(0,data[3])
        e6.insert(0,data[4])
        e7.insert(0,data[5])
        e8.insert(0,data[6])
        e9.insert(0,data[7])
        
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
        xg=e7.get()
        xh=int(e8.get())
        xj=e9.get()
        
        
        sql="update staff set sname='%s',address='%s',phone='%s',emailid='%s',deptid='%d',dateofjoin='%s',ctc='%d',Remark='%s' where staffid=%d" %(xb,xc,xd,xe,xf,xg,xh,xj,xa)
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
        e7.delete(0,100)
        e8.delete(0,100)
        e9.delete(0,100)
        
    head=Label(t,text='STAFF UPDATE DATA',font=('comic sans ms',30 ,"bold",'underline','italic'),fg='white',bg='coral')
    head.place(x=500,y=10)     
    
    a=Label(t,text='Staffid',font=('arial black',20,"bold",'underline'),fg='black',bg='coral')
    a.place(x=450,y=140)
    e1=ttk.Combobox(t)
    e1.place(x=650,y=150)
    filldata()
    b=Label(t,text='Staff Name:-',font=('arial black',20,"bold",'underline'),fg='black',bg='coral')
    b.place(x=50,y=300)
    e2=Entry(t,width=20)
    e2.place(x=250,y=320)
    c=Label(t,text='Address:-',font=('arial black',20,"bold",'underline'),fg='black',bg='coral')
    c.place(x=50,y=400)
    e3=Entry(t,width=20)
    e3.place(x=250,y=420)
    d=Label(t,text='Phone:-',font=('arial black',20,"bold",'underline'),fg='black',bg='coral')
    d.place(x=50,y=500)
    e4=Entry(t,width=20)
    e4.place(x=250,y=520)
    f=Label(t,text='Email id:-',font=('arial black',20,"bold",'underline'),fg='black',bg='coral')
    f.place(x=50,y=600)
    e5=Entry(t,width=20)
    e5.place(x=250,y=600)
    g=Label(t,text='Dept id:-',font=('arial black',20,"bold",'underline'),fg='black',bg='coral')
    g.place(x=650,y=300)
    e6=Entry(t,width=20)
    e6.place(x=850,y=320)
    h=Label(t,text='Date of join:-',font=('arial black',20,"bold",'underline'),fg='black',bg='coral')
    h.place(x=650,y=400)
    e7=Entry(t,width=20)
    e7.place(x=850,y=420)
    i=Label(t,text='CTC:-',font=('arial black',20,"bold",'underline'),fg='black',bg='coral')
    i.place(x=650,y=500)
    e8=Entry(t,width=20)
    e8.place(x=850,y=520)
    j=Label(t,text='Remark:-',font=('arial black',20,"bold",'underline'),fg='black',bg='coral')
    j.place(x=650,y=600)
    e9=Entry(t,width=20)
    e9.place(x=850,y=620)
    b1=Button(t,text='Find',bd=5,width=20,fg='white',bg='coral',font=('arial black',15,"bold",'italic'),command=finddata)
    b1.place(x=600,y=220)
    b2=Button(t,text='update',bd=10,width=15,fg='black',bg='coral',font=('arial black',15,"bold",'italic'),command=updatedata)
    b2.place(x=250,y=670)
    b3=Button(t,text='Close',bd=10,width=15,fg='black',bg='white',font=('arial black',15,"bold",'italic'),command=close)
    b3.place(x=550,y=670)
    t.mainloop()