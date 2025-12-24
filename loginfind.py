import tkinter
import pymysql
from tkinter import*
from tkinter import ttk
t=tkinter.Tk()
t.geometry('800x800')
z=Canvas(t,width=800,height=800,bg='sky blue')
z.place(x=20,y=20)
z=Canvas(t,bg='sky blue')
z.pack(fill='both',expand=True)

def close():
    t.destroy()
def finddata():
    db=pymysql.connect( host='localhost',user='root',password='root',database='epcs')
    cur=db.cursor()
    xa=int(e1.get())
    sql="select userid,password,email from login where userid=%d"%(xa)
    cur.execute(sql)
    data=cur.fetchone()
    e2.delete(0,100)
    e3.delete(0,100)
    

    
    e2.insert(0,str(data[0]))
    e3.insert(0,str(data[1]))
    
    
    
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
a=Label(t,text='User Id',bg='sky blue',font=("Bernard MT Condensed", 25))
a.place(x=50,y=150)
e1=ttk.Combobox(t,width=27)
filldata()
e1.place(x=300,y=165)
b1=Button(t,text='Find',bd=10,width=15,bg='ivory',command=finddata,font=("georgia",12))
b1.place(x=50,y=400)

b=Label(t,text='Password',bg='sky blue',font=("Bernard MT Condensed", 25))
b.place(x=50,y=200)
e2=Entry(t,width=30)
e2.place(x=300,y=215)

c=Label(t,text='Email-ID',bg='sky blue',font=("Bernard MT Condensed", 25))
c.place(x=50,y=250)
e3=Entry(t,width=30)
e3.place(x=300,y=265)


head=Label(t,text='Login Find Data ',font=('arial',30 ,"bold",'underline','italic'),fg='blue',bg='sky blue')
head.place(x=240,y=10)


b2=Button(t,text='Close',bd=10,width=15,bg='ivory',command=close,font=("georgia",12))
b2.place(x=250,y=400)
t.mainloop()
# FILL AND FIND DATA