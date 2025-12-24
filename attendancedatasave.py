import tkinter
import pymysql
from tkinter import*
from tkinter import ttk
from tkinter import messagebox
def showattendancedatasave():
        
    import datetime
    t=tkinter.Tk()
    t.geometry('800x800')
    t.title('Save')
    
    l=Canvas(t,height=750,width=750,bg='pink')
    l.place(x=20,y=20)
    l=Canvas(t,bg='pink')
    l.pack(fill='both',expand=True)
    
    def close():
        t.destroy()
    
    def showmoth():
        
        d=datetime.datetime.now()
        s=d.month
        if s==1:
            e3.insert(0,"jan")
        if s==2:
            e3.insert(0,"Feb")
        if s==3:
            e3.insert(0,"Mar")
        if s==4:
            e3.insert(0,"Apr")    
        if s==5:
            e3.insert(0,"May")
        if s==6:
            e3.insert(0,"jun")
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
        sql="select staffid from attendancedata"
        cur.execute(sql)
        data=cur.fetchall()
        for res in data:
            lt.append(res[0])
            e1['values']=lt
    
    def checkdata():
        db=pymysql.connect(host='localhost',user='root',password='root',database='epcs')
        cur=db.cursor()
        xa=int(e1.get())
        sql="select count(*) from attendancedata where staffid=%d"%(xa)
        cur.execute(sql)
        data=cur.fetchone()
        if data[0]==0:
            mes.config(fg='Black')
            mes.config(text='ok allowed')
        else:
            mes.config(fg='Black')
            mes.config(text='Not Allowed')
        db.close() 
    
    def savedata():
        db=pymysql.connect(host='localhost',user='root',password='root',database='epcs')
        cur=db.cursor()
        
        xa=int(e1.get())
        xb=e2.get()
        xc=e3.get()
        xd=int(e4.get())
        
        sql="insert into attendancedata values('%d','%s','%s','%d')" %(xa,xb,xc,xd)
        cur.execute(sql)    
        db.commit()
        messagebox.showinfo('Hi','saved')
        db.close()
        e1.delete(0,100)    
        e2.delete(0,100)
        e3.delete(0,100)
        e4.delete(0,100)
        
    
    
    
    head=Label(t,text='ATTENDANCE SAVE DATA',font=('impect',30 ,"bold",'underline'),fg='GRAY',bg='PINK')
    head.place(x=500,y=10) 
    mes=Label(t,text='',bg='pink',font=('arial',25,'underline','italic'))
    mes.place(x=950,y=200)
    
    a=Label(t,text='Staffid:-',font=('arial black',20,"bold",'underline'),fg='black',bg='PINK')
    a.place(x=450,y=140)
    e1=ttk.Combobox(t)
    e1.place(x=650,y=150)
    filldata()
    
    b=Label(t,text='Data of Present:-',font=('arial black',20,"bold",'underline'),fg='black',bg='PINK')
    b.place(x=50,y=350)
    e2=Entry(t,width=20)
    e2.place(x=50,y=450)
    c=Label(t,text='Month:-',font=('arial black',20,"bold",'underline'),fg='black',bg='PINK')
    c.place(x=400,y=350)
    e3=Entry(t,width=20)
    e3.place(x=400,y=450)
    showmoth()
    d=Label(t,text='Status:-',font=('arial black',20,"bold",'underline'),fg='black',bg='PINK')
    d.place(x=600,y=350)
    e4=Entry(t,width=20)
    e4.place(x=600,y=450)
    
    b1=Button(t,text='Save',bd=10,width=15,fg='black',bg='PINK',font=('arial black',15,"bold",'italic'),command=savedata)
    b1.place(x=50,y=570)
    b2=Button(t,text='Check',bd=5,width=15,fg='black',bg='PINK',font=('arial black',10,"bold",'italic'),command=checkdata)
    b2.place(x=750,y=200)
    b3=Button(t,text='Mail',bd=10,width=15,fg='black',bg='PINK',font=('arial black',15,"bold",'italic'))
    b3.place(x=300,y=570)
    b3=Button(t,text='Close',bd=5,width=15,fg='black',bg='white',font=('arial black',15,"bold",'italic'),command=close)
    b3.place(x=600,y=570)
    t.mainloop()