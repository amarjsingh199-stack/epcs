import tkinter
import pymysql
from tkinter import*
from tkinter import ttk
from tkinter import messagebox
def showdepartmentshow():
        
    t=tkinter.Tk()
    t.geometry('800x800')
    t.title('Show')
    
    l=Canvas(t,height=750,width=750,bg='green')
    l.place(x=20,y=20)
    l=Canvas(t,bg='green')
    l.pack(fill='both',expand=True)
    
    
    def close():
        t.destroy()
    
    
    def filldata():
        db=pymysql.connect(host='localhost',user='root',password='root',database='epcs')
        cur=db.cursor()
        sql="select * from department"
        msg="\n"
        cur.execute(sql)
        data=cur.fetchall()
        for res in data:
            msg=msg+str(res[0])+"\t"
            msg=msg+res[1]+"\t"
            msg=msg+res[2]+"\t"
            msg=msg+res[3]+"\t"
            msg=msg+res[4]+"\n"
           
        db.close()
        e.insert(END,msg)
    
    head=Label(t,text='DEPARTMENT SHOW DATA',font=('algerian',35 ,"bold",'underline','italic'),fg='white',bg='green')
    head.place(x=500,y=10) 
    
    
    e=Text(t,width=80,height=40)
    e.place(x=300,y=150)
    filldata()
    b1=Button(t,text='Close',bd=5,width=18,fg='white',bg='green',font=('arial black',15,"bold",'italic'),command=close)
    b1.place(x=130,y=280)
    t.mainloop()
    
