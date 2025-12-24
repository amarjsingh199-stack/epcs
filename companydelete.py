import tkinter
import pymysql
from tkinter import*
from tkinter import ttk
from tkinter import messagebox
def showcompanydelete():
        
    t=tkinter.Tk()
    t.geometry('800x800')
    t.title('Delete')
    
    z=Canvas(t,width=800,height=800,bg='Light green')
    z.place(x=20,y=20)
    z=Canvas(t,bg='Light green')
    z.pack(fill='both',expand=True)


        
    def close():
        t.destroy()
    
    
    def filldata():
        db=pymysql.connect( host='localhost',user='root',password='root',database='epcs')
        cur=db.cursor()
        lt=[]
        sql="select compid from companydata"
        cur.execute(sql)
        data=cur.fetchall()
        for res in data:
            lt.append(res[0])
            e1['values']=lt
            
    def deldata():
        db=pymysql.connect(host='localhost',user='root',password='root',database='epcs')
        cur=db.cursor()
        xa=int(e1.get())
        
        sql="delete from companydata where compid=%d"%(xa)
        cur.execute(sql)
        db.commit()
        messagebox.showinfo('Hi','Deleted')
        db.close()
        e1.delete(0,100)
        
    head=Label(t,text='DELETE ID',font=('algerian',35 ,"bold",'underline','italic'),fg='indigo',bg='light green')
    head.place(x=500,y=10)
    
    
    a=Label(t,text='Compid',font=('arial black',30,"bold",'underline','italic'),fg='black',bg='light green')
    a.place(x=150,y=200)
    e1=ttk.Combobox(t)
    e1.place(x=400,y=220)
    filldata()
    b1=Button(t,text='Delete',bd=5,width=10,bg='light green',font=('arial black',15,"bold",'italic'),command=deldata)
    b1.place(x=150,y=300)
    b2=Button(t,text='close',bd=5,width=10,bg='light green',font=('arial black',15,"bold",'italic'),command=close)
    b2.place(x=450,y=300)
    t.mainloop()