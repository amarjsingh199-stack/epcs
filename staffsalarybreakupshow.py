import tkinter
import pymysql
from tkinter import*
from tkinter import ttk
from tkinter import messagebox
def staffsalarybreakupshow():
        
    t=tkinter.Tk()
    t.geometry('800x800')
    t.title('Show')
    
    l=Canvas(t,height=750,width=750,bg='Red')
    l.place(x=20,y=20)
    l=Canvas(t,bg='Red')
    l.pack(fill='both',expand=True)
    
    def filldata():
        db=pymysql.connect(host='localhost',user='root',password='root',database='epcs')
        cur=db.cursor()
        sql="select * from staffsalarybreakup"
        msg="\n"
        cur.execute(sql)
        data=cur.fetchall()
        for res in data:
            msg=msg+str(res[0])+"\t"
            msg=msg+str(res[1])+"\t"
            msg=msg+str(res[2])+"\t"
            msg=msg+str(res[3])+"\t"
            msg=msg+str(res[4])+"\t"
            msg=msg+str(res[5])+"\n"
            
            
        db.close()
        e.insert(END,msg)
    
    head=Label(t,text='SALARY BREAKUP SHOW DATA',font=('comic sans ms',35 ,"bold",'underline','italic'),fg='white',bg='RED')
    head.place(x=500,y=10) 
    
    
    e=Text(t,width=100,height=40)
    e.place(x=300,y=150)
    filldata()
    t.mainloop()