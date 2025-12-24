import tkinter
import pymysql
from tkinter import*
from tkinter import ttk
from tkinter import messagebox
def showstaffshow():
        
            
    t=tkinter.Tk()
    t.geometry('800x800')
    t.title('Show')
    
    l=Canvas(t,height=750,width=750,bg='coral')
    l.place(x=20,y=20)
    l=Canvas(t,bg='coral')
    l.pack(fill='both',expand=True)
    
    def close():
        t.destroy()
    def filldata():
        db=pymysql.connect(host='localhost',user='root',password='root',database='epcs')
        cur=db.cursor()
        sql="select * from staff"
        msg="\n"
        cur.execute(sql)
        data=cur.fetchall()
        for res in data:
            msg=msg+str(res[0])+"\t"
            msg=msg+res[1]+"\t"
            msg=msg+res[2]+"\t"
            msg=msg+res[3]+"\t"
            msg=msg+res[4]+"\t"
            msg=msg+str(res[5])+"\t"
            msg=msg+res[6]+"\t"
            msg=msg+str(res[7])+"\t"
            msg=msg+res[8]+"\n"
            
        db.close()
        e.insert(END,msg)
    
    head=Label(t,text='STAFF SHOW DATA',font=('comic sans ms',35 ,"bold",'underline','italic'),fg='white',bg='CORAL')
    head.place(x=500,y=10) 
    
    
    e=Text(t,width=100,height=40)
    e.place(x=300,y=150)
    b1=Button(t,text='Close',bd=5,width=20,fg='black',bg='white',font=('arial black',10,"bold",'italic'),command=close)
    b1.place(x=70,y=550)
    filldata()
    t.mainloop()