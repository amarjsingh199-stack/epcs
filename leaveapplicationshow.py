import tkinter
import pymysql
from tkinter import*
from tkinter import ttk
from tkinter import messagebox
def showleaveapplicationshow():
        
    t=tkinter.Tk()
    t.geometry('800x800')
    t.title('Show')
    
    l=Canvas(t,height=750,width=750,bg='orange')
    l.place(x=20,y=20)
    l=Canvas(t,bg='orange')
    l.pack(fill='both',expand=True)
    
    def filldata():
        db=pymysql.connect(host='localhost',user='root',password='root',database='epcs')
        cur=db.cursor()
        sql="select * from leaveapplication"
        msg="\n"
        cur.execute(sql)
        data=cur.fetchall()
        for res in data:
            msg=msg+str(res[0])+"\t"
            msg=msg+str(res[1])+"\t"
            msg=msg+res[2]+"\t"
            msg=msg+str(res[3])+"\n"
            
        db.close()
        e.insert(END,msg)
    
    head=Label(t,text='LEAVEAPPLICATION SHOW DATA',font=('impect',30 ,"bold",'underline'),fg='black',bg='orange')
    head.place(x=500,y=10)
    
    
    e=Text(t,width=80,height=40)
    e.place(x=200,y=100)
    filldata()
    t.mainloop()