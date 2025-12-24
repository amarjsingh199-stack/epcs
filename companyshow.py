import tkinter
import pymysql
from tkinter import*
from tkinter import ttk
from tkinter import messagebox
def showcompanyshow():
        
    t=tkinter.Tk()
    t.geometry('800x800')
    t.title('Show')
    
    
    d=Canvas(t,height=700,width=700,bg='light green')
    d.place(x=500,y=500)
    d=Canvas(t,bg='Light green')
    d.pack(fill='both',expand=True)
    
    
    def close():
        t.destroy()
    
    
    
    def filldata():
        db=pymysql.connect(host='localhost',user='root',password='root',database='epcs')
        cur=db.cursor()
        sql="select * from companydata"
        msg="\n"
        cur.execute(sql)
        data=cur.fetchall()
        for res in data:
            msg=msg+str(res[0])+"\t"
            msg=msg+res[1]+"\t"
            msg=msg+res[2]+"\t"
            msg=msg+res[3]+"\t"
            msg=msg+res[4]+"\t"
            msg=msg+str(res[5])+"\n"
        db.close()
        e.insert(END,msg)
    
    
    head=Label(t,text='COMPANY SHOW DATA',font=('algerian',35 ,"bold",'underline','italic'),fg='indigo',bg='light green')
    head.place(x=500,y=10) 
    
    
    e=Text(t,width=100,height=40)
    e.place(x=400,y=100)
    filldata()
    b1=Button(t,text='Close',bd=10,width=15,bg='light green',font=('arial black',15,"bold",'italic'),command=close)
    b1.place(x=150,y=580)
    t.mainloop()