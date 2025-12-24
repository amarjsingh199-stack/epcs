import pymysql
from tkinter import*
import tkinter
from tkinter import ttk
from tkinter import messagebox
t=tkinter.Tk()
t.geometry('800x800')
t.title(' login savedata')
z=Canvas(t,width=800,height=800,bg='skyblue')
z.place(x=20,y=20)
z=Canvas(t,bg='skyblue')
z.pack(fill='both',expand=True)
def close():
    t.destroy()

def checkdata():
    db=pymysql.connect( host='localhost',user='root',password='root',database='epcs')
    cur=db.cursor()
    xa=int(e1.get())
    sql="select count(*) from login where userid=%d"%(xa)
    cur.execute(sql)
    data=cur.fetchone()
    if data[0]==0:
        mes.config(fg='green')
        mes.config(text='ok Allowed')
    else:
       mes.config (fg='red')
       mes.config(text='NOt allowed')
       
    db.close()
   
def savedata():
    db=pymysql.connect( host='localhost',user='root',password='root',database='epcs')
    cur=db.cursor()
    xa=e1.get()
    xb=e2.get()
    xc=e3.get()
    
    sql="insert into login values('%s','%s','%s')"%(xa,xb,xc)
    cur.execute(sql)
    db.commit()
    messagebox.showinfo('hi','Data save')  
    db.close()
    t.config(bg='blue')
    e1.delete(0,100)
    e2.delete(0,100)
    e3.delete(0,100)
    

def filldata():
    db=pymysql.connect( host='localhost',user='root',password='root',database='epcs')
    cur=db.cursor()
    lt=[]
    sql="select userid from login"
    cur.execute(sql)
    data=cur.fetchall()
    for res in data:
        lt.append(res[0])
        e1['values']=lt
def finddata():
    db=pymysql.connect( host='localhost',user='root',password='root',database='epcs')
    cur=db.cursor()
    xa=int(e1.get())
    sql="select userid,password,email from  login where userid=%d"%(xa)
    cur.execute(sql)
    data=cur.fetchone()
    e2.delete(0,100)
    e3.delete(0,100)
    

    
    e2.insert(0,str(data[0]))
    e3.insert(0,str(data[1]))
    

mes=Label(t,text='',bg='sky blue',font=("georgia", 25))
mes.place(x=600,y=400)

a=Label(t,text='User Id',bg='sky blue',font=("georgia", 25))
a.place(x=50,y=150)
e1=ttk.Combobox(t,width=27)
filldata()
e1.place(x=300,y=165)

b=Label(t,text='password',bg='sky blue',font=("georgia", 25))
b.place(x=50,y=200)
e2=Entry(t,width=30)
e2.place(x=300,y=215)

c=Label(t,text='emailid',bg='sky blue',font=("georgia", 25))
c.place(x=50,y=250)
e3=Entry(t,width=30)
e3.place(x=300,y=265)


head=Label(t,text='Login Save Data',font=('arial',30 ,"bold",'underline','italic'),fg='blue',bg='sky blue')
head.place(x=250,y=10)



b1=Button(t,text='Save',bd=10,width=15,bg='ivory',command=savedata,font=("arial",10))
b1.place(x=50,y=450)
b2=Button(t,text='Check',bd=10,width=15,bg='ivory',command=checkdata,font=("arial",10))
b2.place(x=250,y=450)
b3=Button(t,text='close',bd=10,width=15,bg='ivory',command=close,font=("arial",10))
b3.place(x=450,y=450)

t.mainloop()
# check data with out messagebox in orderdataSAVE DATA