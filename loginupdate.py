import tkinter
import pymysql
from tkinter import*
from tkinter import ttk
from tkinter import messagebox
t=tkinter.Tk()
t.geometry('800x800')
z=Canvas(t,width=800,height=800,bg='sky blue')
z.place(x=20,y=20)
z=Canvas(t,bg='sky blue')
z.pack(fill='both',expand=True) 
def close():
    t.destroy()
def finddata():
    db=pymysql.connect(host='localhost',user='root',password='root',database='epcs')
    cur=db.cursor()
    xa=e1.get()
    sql="select password,email from login where userid=%s" %(xa)
    cur.execute(sql)
    data=cur.fetchone()
    e2.delete(0,100)
    e3.delete(0,100)
    e2.insert(0,data[0])
    e3.insert(0,data[1])
    db.close()
    
    
def filldata() :
    db=pymysql.connect(host='localhost',user='root',password='root',database='epcs')
    cur=db.cursor()
    lt=[]
    sql="select userid from login"
    cur.execute(sql)
    data=cur.fetchall()
    for res in data:
        lt.append(res[0])
    e1['values']=lt
def updatedata():
    db=pymysql.connect(host='localhost',user='root',password='root',database='epcs')
    cur=db.cursor()
    xa=e1.get()
    xb=e2.get()
    xc=e3.get()
    sql = "update login set password='%s',email='%s' where userid='%s'"%(xb,xc,xa)
    cur.execute(sql)
    db.commit()
    db.close()
    messagebox.showinfo('hi','updatedone')
    e1.delete(0,100)
    e2.delete(0,100)
    e3.delete(0,100)
     
 
a=Label(t,text='UserId',bg='sky blue',font=("Bernard MT Condensed", 25))
a.place(x=50,y=150)
e1=ttk.Combobox(t,width=27)
filldata()
e1.place(x=300,y=165)

b=Label(t,text='Password',bg='sky blue',font=("Bernard MT Condensed", 25))
b.place(x=50,y=200)
e2=Entry(t,width=30)
e2.place(x=300,y=215)

c=Label(t,text='Email-ID',bg='sky blue',font=("Bernard MT Condensed", 25))
c.place(x=50,y=250)
e3=Entry(t,width=30)
e3.place(x=300,y=265)




head=Label(t,text='Login Update Data ',font=('arial',30 ,"bold",'underline','italic'),fg='blue',bg='sky blue')
head.place(x=210,y=10)

b1=Button(t,text='Close',bd=10,width=15,bg='ivory',command=close,font=("arial",10))
b1.place(x=250,y=400)
b2=Button(t,text='Update',bd=10,width=15,bg='ivory',command=updatedata,font=("arial",10))
b2.place(x=50,y=400)
b3=Button(t,text='Fill Data',bd=10,width=15,bg='ivory',command=finddata,font=("arial",10))
b3.place(x=450,y=400)
t.mainloop()