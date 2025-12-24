import tkinter
import pymysql
from tkinter import*
from tkinter import ttk
from tkinter import messagebox
def showsalarycalculationdelete():
        
    t=tkinter.Tk()
    t.geometry('800x800')
    t.title('Delete')
    
    l=Canvas(t,height=750,width=750,bg='sky blue')
    l.place(x=20,y=20)
    l=Canvas(t,bg='sky blue')
    l.pack(fill='both',expand=True)
    def close():
        t.destroy()
    def filldata():
        db=pymysql.connect( host='localhost',user='root',password='root',database='epcs')
        cur=db.cursor()
        lt=[]
        sql="select staffid from salarycalculation"
        cur.execute(sql)
        data=cur.fetchall()
        for res in data:
            lt.append(res[0])
            e1['values']=lt
    
    def deldata():
        db=pymysql.connect(host='localhost',user='root',password='root',database='epcs')
        cur=db.cursor()
        xa=int(e1.get())
        
        sql="delete from salarycalculation where staffid=%d"%(xa)
        cur.execute(sql)
        db.commit()
        messagebox.showinfo('Hi','Deleted')
        db.close()
        e1.delete(0,100)
        
    head=Label(t,text='SALARY CALCULATE DELETE DATA',font=('impect',30 ,"bold",'underline'),fg='black',bg='sky blue')
    head.place(x=500,y=10) 
    
    
    a=Label(t,text='staffid',font=('arial black',30,"bold",'underline','italic'),fg='black',bg='sky blue')
    a.place(x=150,y=200)
    e1=ttk.Combobox(t)
    e1.place(x=400,y=220)
    filldata()
    b1=Button(t,text='Delete',bd=10,width=20,fg='black',bg='coral',font=('arial black',15,"bold",'italic'),command=deldata)
    b1.place(x=150,y=350)
    b1=Button(t,text='Close',bd=10,width=20,fg='black',bg='white',font=('arial black',15,"bold",'italic'),command=close)
    b1.place(x=150,y=500)
    t.mainloop()