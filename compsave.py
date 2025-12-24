import tkinter
import pymysql
from tkinter import*
from tkinter import ttk
from tkinter import messagebox
def showcompanysave():
        
    t=tkinter.Tk()
    
    t.geometry('1000x1000')
    t.title('Save')
    
    l=Canvas(t,height=750,width=750,bg='Light green')
    l.place(x=20,y=20)
    l=Canvas(t,bg='Light green')
    l.pack(fill='both',expand=True)


        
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
    
    def checkdata():
        db=pymysql.connect(host='localhost',user='root',password='root',database='epcs')
        cur=db.cursor()
        xa=int(e1.get())
        sql="select count(*) from companydata where compid=%d" %(xa)
        cur.execute(sql)
        data=cur.fetchone()
        if data[0]==0:
            mes.config(fg='Red')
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
        xd=e4.get()
        xe=e5.get()
        xf=int(e6.get())
        sql="insert into companydata values('%d','%s','%s','%s','%s','%d')" %(xa,xb,xc,xd,xe,xf)
        cur.execute(sql)    
        db.commit()
        messagebox.showinfo('Hi','saved')
        db.close()
        e1.delete(0,100)    
        e2.delete(0,100)
        e3.delete(0,100)
        e4.delete(0,100)
        e5.delete(0,100)
        e6.delete(0,100)
    
    head=Label(t,text='Company Save Data',font=('algerian',30 ,"bold",'underline','italic'),fg='indigo',bg='light green')
    head.place(x=500,y=10)
    mes=Label(t,text='',bg='light green',font=('algerian',30,'underline','italic',"bold"))
    mes.place(x=900,y=500) 
    
    a=Label(t,text='Compid',font=('arial black',25,"bold",'underline','italic'),fg='black',bg='light green')
    a.place(x=50,y=100)
    e1=ttk.Combobox(t)
    e1.place(x=300,y=120)
    filldata()
    b=Label(t,text='Cname',font=('arial black',25,"bold",'underline','italic'),fg='black',bg='light green')
    b.place(x=50,y=200)
    e2=Entry(t,width=20)
    e2.place(x=300,y=220)
    c=Label(t,text='Address',font=('arial black',25,"bold",'underline','italic'),fg='black',bg='light green')
    c.place(x=50,y=300)
    e3=Entry(t,width=20)
    e3.place(x=300,y=320)
    d=Label(t,text='Phone',font=('arial black',25,"bold",'underline','italic'),fg='black',bg='light green')
    d.place(x=700,y=100)
    e4=Entry(t,width=20)
    e4.place(x=900,y=120)
    f=Label(t,text='Emailid',font=('arial black',25,"bold",'underline','italic'),fg='black',bg='light green')
    f.place(x=700,y=200)
    e5=Entry(t,width=50)
    e5.place(x=900,y=220)
    g=Label(t,text='Regno',font=('arial black',25,"bold",'underline','italic'),fg='black',bg='light green')
    g.place(x=700,y=300)
    e6=Entry(t,width=20)
    e6.place(x=900,y=320)
    b1=Button(t,text='Check',bd=10,width=15,bg='light green',command=checkdata)
    b1.place(x=400,y=600)
    b2=Button(t,text='Save',bd=10,width=15,bg='light green',command=savedata)
    b2.place(x=200,y=600)
    b3=Button(t,text='Close',bd=10,width=15,bg='light green',command=close)
    b3.place(x=600,y=600)
    t.mainloop()