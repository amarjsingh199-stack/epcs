import tkinter
import pymysql
from tkinter import*
from tkinter import ttk
from tkinter import messagebox
def showleaveinfoshow():
        
    t=tkinter.Tk()
    t.geometry('800x800')
    t.title('Show')
    
    l=Canvas(t,height=750,width=750,bg='violet')
    l.place(x=20,y=20)
    l=Canvas(t,bg='violet')
    l.pack(fill='both',expand=True)
    
    def close():
        t.destroy()
    
    
    def filldata():
        db=pymysql.connect(host='localhost',user='root',password='root',database='epcs')
        cur=db.cursor()
        sql="select * from leaveinfo"
        msg="\n"
        cur.execute(sql)
        data=cur.fetchall()
        for res in data:
            msg=msg+str(res[0])+"\t"
            msg=msg+res[1]+"\t"
            msg=msg+res[2]+"\n"
            
            
        db.close()
        e.insert(END,msg)
    
    head=Label(t,text='LEAVEINFO SHOW DATA',font=('impect',30 ,"bold",'underline'),fg='black',bg='violet')
    head.place(x=500,y=10)
    
    
    e=Text(t,width=100,height=40)
    e.place(x=200,y=100)
    filldata()
    t.mainloop()