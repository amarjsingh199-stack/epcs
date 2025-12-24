import tkinter
import pymysql
from tkinter import*
from tkinter import ttk
from tkinter import messagebox
def showstaffsalarybreakupsave():
        
            
    t=tkinter.Tk()
    t.geometry('800x800')
    t.title('Save')
    
    l=Canvas(t,height=750,width=750,bg='Red')
    l.place(x=20,y=20)
    l=Canvas(t,bg='Red')
    l.pack(fill='both',expand=True)
    
    def close():
        t.destroy()
    
    
    def filldata():
        db=pymysql.connect( host='localhost',user='root',password='root',database='epcs')
        cur=db.cursor()
        lt=[]
        sql="select staffid from staffsalarybreakup"
        cur.execute(sql)
        data=cur.fetchall()
        for res in data:
            lt.append(res[0])
            e1['values']=lt
    
    def calc():
        xa=int(e2.get())
        bs=round(xa*0.06)
        pf=round(bs*0.12)
        allowance=round(xa-(bs+pf))
        pm=round((bs+allowance)/12)
        e3.delete(0,END)
        e4.delete(0,END)
        e5.delete(0,END)
        e6.delete(0,END)
        e3.insert(0,bs)
        e4.insert(0,pf)
        e5.insert(0,allowance)
        e6.insert(0,pm)
        
    
    def checkdata():
        db=pymysql.connect(host='localhost',user='root',password='root',database='epcs')
        cur=db.cursor()
        xa=int(e1.get())
        sql="select count(*) from staffsalarybreakup where staffid=%d" %(xa)
        cur.execute(sql)
        data=cur.fetchone()
        if data[0]==0:
            mes.config(fg='Black')
            mes.config(text='ok allowed')
        else:
            mes.config(fg='Black')
            mes.config(text='Not Allowed')
        db.close() 
    
    def savedata():
        db=pymysql.connect(host='localhost',user='root',password='root',database='epcs')
        cur=db.cursor()
        
        xa=int(e1.get())
        xb=int(e2.get())
        xc=int(e3.get())
        xd=int(e4.get())
        xe=int(e5.get())
        xf=int(e6.get())
        
        
        sql="insert into staffsalarybreakup values('%d','%d','%d','%d','%d','%d')" %(xa,xb,xc,xd,xe,xf)
        cur.execute(sql)    
        db.commit()
        messagebox.showinfo('Hi','saved')
        db.close()
        e1.delete(0,100)    
        e2.delete(0,100)
        e3.delete(0,100)
        e4.delete(0,100)
        e5.delete(0,100) 
        e6.delete(0,100)
        
    head=Label(t,text='SALARY BREAKUP SAVE DATA',font=('comic sans ms',30 ,"bold",'underline','italic'),fg='white',bg='red')
    head.place(x=500,y=10) 
        
        
    mes=Label(t,text='',bg='red',font=('comic sans ms',30,'underline','italic'))
    mes.place(x=950,y=200)
    a=Label(t,text='Staffid:-',font=('arial black',20,"bold",'underline'),fg='black',bg='red')
    a.place(x=450,y=140)
    e1=ttk.Combobox(t)
    e1.place(x=650,y=150)
    filldata()
    b=Label(t,text='CTC:-',font=('arial black',20,"bold",'underline'),fg='black',bg='red')
    b.place(x=50,y=300)
    e2=Entry(t,width=20)
    e2.place(x=150,y=320)
    c=Label(t,text='Basic:-',font=('arial black',20,"bold",'underline'),fg='black',bg='red')
    c.place(x=50,y=400)
    e3=Entry(t,width=20)
    e3.place(x=150,y=420)
    d=Label(t,text='PF:-',font=('arial black',20,"bold",'underline'),fg='black',bg='red')
    d.place(x=50,y=500)
    e4=Entry(t,width=20)
    e4.place(x=150,y=520)
    f=Label(t,text='Allowance:-',font=('arial black',20,"bold",'underline'),fg='black',bg='red')
    f.place(x=350,y=300)
    e5=Entry(t,width=20)
    e5.place(x=550,y=320)
    g=Label(t,text='permonth:-',font=('arial black',20,"bold",'underline'),fg='black',bg='red')
    g.place(x=350,y=400)
    e6=Entry(t,width=20)
    e6.place(x=550,y=420)    
    b1=Button(t,text='Save',bd=10,width=15,fg='white',bg='red',font=('arial black',15,"bold",'italic'),command=savedata)
    b1.place(x=100,y=570)
    b2=Button(t,text='Check',bd=5,width=15,fg='white',bg='red',font=('arial black',10,"bold",'italic'),command=checkdata)
    b2.place(x=750,y=200)
    b3=Button(t,text='Mail',bd=10,width=15,fg='white',bg='red',font=('arial black',15,"bold",'italic'))
    b3.place(x=400,y=570)
    b4=Button(t,text='Calculate',bd=10,width=15,fg='black',bg='white',font=('arial black',15,"bold",'italic'),command=calc)
    b4.place(x=900,y=500)
    b5=Button(t,text='Close',bd=10,width=15,fg='black',bg='white',font=('arial black',15,"bold",'italic'),command=close)
    b5.place(x=400,y=670)
    
    t.mainloop()