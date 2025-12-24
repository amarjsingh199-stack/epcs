import tkinter
import pymysql
from tkinter import*
from tkinter import ttk
from tkinter import messagebox
def showleaveinfodelete():
        
    t=tkinter.Tk()
    t.geometry('800x800')
    t.title('Delete')
    
    l=Canvas(t,height=750,width=750,bg='violet')
    l.place(x=20,y=20)
    l=Canvas(t,bg='violet')
    l.pack(fill='both',expand=True)
    
    def close():
        t.destroy()
    
    def deldata():
        db=pymysql.connect(host='localhost',user='root',password='root',database='epcs')
        cur=db.cursor()
        xa=int(e1.get())
        
        sql="delete from leaveinfo where leaveid=%d"%(xa)
        cur.execute(sql)
        db.commit()
        messagebox.showinfo('Hi','Deleted')
        db.close()
        e1.delete(0,100)
        
    
    def filldata():
        db=pymysql.connect( host='localhost',user='root',password='root',database='epcs')
        cur=db.cursor()
        lt=[]
        sql="select leaveid from leaveinfo"
        cur.execute(sql)
        data=cur.fetchall()
        for res in data:
            lt.append(res[0])
            e1['values']=lt
    
    head=Label(t,text='LEAVEINFO DELETE ID',font=('impect',30 ,"bold",'underline'),fg='black',bg='violet')
    head.place(x=500,y=10) 
    
    
    a=Label(t,text='Leaveid:-',font=('arial black',20,"bold",'underline'),fg='black',bg='violet')
    a.place(x=150,y=200)
    e1=ttk.Combobox(t)
    e1.place(x=400,y=210)
    filldata()
    b1=Button(t,text='Delete',bd=10,width=20,fg='black',bg='VIOLET',font=('arial black',15,"bold",'italic'),command=deldata)
    b1.place(x=150,y=300)
    b2=Button(t,text='Close',bd=10,width=20,fg='black',bg='white',font=('arial black',15,"bold",'italic'),command=close)
    b2.place(x=150,y=400)
    t.mainloop()