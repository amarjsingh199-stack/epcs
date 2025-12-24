import tkinter
import pymysql
import tkinter 
from tkinter import messagebox
from tkinter import*
from tkinter import ttk
t=tkinter.Tk()
t.geometry('600x600')
z=Canvas(t,width=800,height=800,bg='sky blue')
z.place(x=20,y=20)
z=Canvas(t,bg='sky blue')
z.pack(fill='both',expand=True)

def Deletedata():
    db=pymysql.connect( host='localhost',user='root',password='root',database='epcs')
    cur=db.cursor()
    xa=int(e1.get())
    sql="delete from login where userid=%d"%(xa)
    cur.execute(sql)
    db.commit()
    messagebox.showinfo('hi','Delete')
    db.close()
    e1.delete(0,100)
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
head=Label(t,text='login Delete Data',font=('arial',30 ,"bold",'underline','italic'),fg='blue',bg='sky blue')
head.place(x=100,y=10)

a=Label(t,text='User Id',bg='sky blue',font=("georgia", 25))
a.place(x=50,y=150)
e1=ttk.Combobox(t,width=27)
filldata()
e1.place(x=220,y=160)

b1=Button(t,text='Delete',bd=10,width=15,bg='sky blue',command=Deletedata,font=("georgia",12))
b1.place(x=180,y=300)
t.mainloop()
# DELETE DATA