import tkinter
from tkinter import*
from tkinter import ttk
from tkinter import messagebox
import pymysql
t=tkinter.Tk()
t.title('login show')
t.geometry('1000x1000')
z=Canvas(t,width=800,height=800,bg='sky blue')
z.place(x=20,y=20)
z=Canvas(t,bg='sky blue')
z.pack(fill='both',expand=True)

def filldata():
    db=pymysql.connect(host='localhost',user='root',password='root',database='epcs')
    cur=db.cursor()
    sql="select * from login"
    msg="\n"
    cur.execute(sql)
    data=cur.fetchall()
    for res in data:
        msg=msg+res[0]+"\t"
        msg=msg+res[1]+"\t"
        msg=msg+res[2]+"\n"
        
        
        
    db.close()
    e.insert(END,msg)
e=Text(t,width=80,height=35,bg="white",font=("Arial Narrow",13))
filldata()
e.place(x=100,y=100)
head=Label(t,text='login show Data',font=('arial',30 ,"bold",'underline','italic'),fg='blue',bg='sky blue')
head.place(x=350,y=10)

t.mainloop()

#showdata