import tkinter
import pymysql
from tkinter import*
from tkinter import ttk
from tkinter import messagebox
def showleaveinfosave():
        
    t=tkinter.Tk()
    t.geometry('800x800')
    t.title('Save')
    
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
    
    
    def checkdata():
        db=pymysql.connect(host='localhost',user='root',password='root',database='epcs')
        cur=db.cursor()
        xa=int(e1.get())
        sql="select count(*) from leaveinfo where leaveid=%d" %(xa)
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
        
        
        
        sql="insert into leaveinfo values('%d','%s','%s')" %(xa,xb,xc)
        cur.execute(sql)    
        db.commit()
        messagebox.showinfo('Hi','saved')
        db.close()
        e1.delete(0,100)    
        e2.delete(0,100)
        e3.delete(0,100)
        
    head=Label(t,text='LEAVEINFO SAVE DATA',font=('impect',30 ,"bold",'underline'),fg='black',bg='violet')
    head.place(x=500,y=10) 
    mes=Label(t,text='',bg='violet',font=('arial',25,'underline','italic'))
    mes.place(x=650,y=300)
    
    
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
     
    b1=Button(t,text='Save',bd=10,width=15,fg='black',bg='violet',font=('arial black',15,"bold",'italic'),command=savedata)
    b1.place(x=50,y=570)
    b2=Button(t,text='Check',bd=5,width=15,fg='black',bg='violet',font=('arial black',10,"bold",'italic'),command=checkdata)
    b2.place(x=650,y=150)
    b3=Button(t,text='Mail',bd=10,width=15,fg='black',bg='white',font=('arial black',15,"bold",'italic'))
    b3.place(x=350,y=570)
    b4=Button(t,text='Close',bd=5,width=15,fg='black',bg='white',font=('arial black',10,"bold",'italic'),command=close)
    b4.place(x=650,y=570)
    t.mainloop()