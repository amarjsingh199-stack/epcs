import tkinter
import pymysql
from tkinter import*
from tkinter import ttk
from tkinter import messagebox
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText

def showstaffsave():
        
    t=tkinter.Tk()
    t.geometry('800x800')
    t.title('Save')
    
    l=Canvas(t,height=750,width=750,bg='coral')
    l.place(x=20,y=20)
    l=Canvas(t,bg='coral')
    l.pack(fill='both',expand=True)
    
    
    def close():
        t.destroy()
    
    
    def sendgmail():
        from_address = "amarjsingh199@gmail.com"
        to_address = e5.get()
        
        # Create message container - the correct MIME type is multipart/alternative.
        msg = MIMEMultipart('alternative')
        msg['Subject'] = e7.get()
        msg['From'] = from_address
        msg['To'] = to_address
        
        # Create the message (HTML).
        Text = e9.get()
        
        # Record the MIME type - text/html.
        part1 = MIMEText(Text, 'html')
        
        # Attach parts into message container
        msg.attach(part1)
        
        # Credentials
        username = 'amarjsingh199@gmail.com'  
        password = 'ryvhzidptxoskdqn'
        
        # Sending the email
        ## note - this smtp config worked for me, I found it googling around, you may have to tweak the # (587) to get yours to work
        server = smtplib.SMTP('smtp.gmail.com', 587) 
        server.ehlo()
        server.starttls()
        server.login(username,password)  
        server.sendmail(from_address, to_address, msg.as_string())  
        server.quit()
        messagebox.showinfo('Hi','Mail send')
    
    
    
    def filldata():
        db=pymysql.connect( host='localhost',user='root',password='root',database='epcs')
        cur=db.cursor()
        lt=[]
        sql="select staffid from staff"
        cur.execute(sql)
        data=cur.fetchall()
        for res in data:
            lt.append(res[0])
            e1['values']=lt
    
    def checkdata():
        db=pymysql.connect(host='localhost',user='root',password='root',database='epcs')
        cur=db.cursor()
        xa=int(e1.get())
        sql="select count(*) from staff where staffid=%d" %(xa)
        cur.execute(sql)
        data=cur.fetchone()
        if data[0]==0:
            mes.config(fg='green')
            mes.config(text='ok allowed')
        else:
            mes.config(fg='black')
            mes.config(text='Not Allowed')
        db.close() 
    
    def savedata():
        db=pymysql.connect(host='localhost',user='root',password='root',database='epcs')
        cur=db.cursor()
        
        xa=int(e1.get())
        xb=e2.get()
        xc=e3.get()
        xd=e4.get()
        xe=e5.get()
        xf=int(e6.get())
        xg=e7.get()
        xh=int(e8.get())
        xj=e9.get()
        
        sql="insert into staff values('%d','%s','%s','%s','%s','%d','%s','%d','%s')" %(xa,xb,xc,xd,xe,xf,xg,xh,xj)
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
        e7.delete(0,100)
        e8.delete(0,100)
        e9.delete(0,100)
        
    head=Label(t,text='STAFF SAVE DATA',font=('comic sans ms',30 ,"bold",'underline','italic'),fg='white',bg='coral')
    head.place(x=500,y=10) 
    
    mes=Label(t,text='',bg='coral',font=('comic sans ms',30,'underline','italic'))
    mes.place(x=950,y=200)
    a=Label(t,text='Staffid',font=('arial black',20,"bold",'underline'),fg='black',bg='coral')
    a.place(x=450,y=140)
    e1=ttk.Combobox(t)
    e1.place(x=650,y=150)
    filldata()
    b=Label(t,text='Staff Name:-',font=('arial black',20,"bold",'underline'),fg='black',bg='coral')
    b.place(x=50,y=300)
    e2=Entry(t,width=20)
    e2.place(x=250,y=320)
    c=Label(t,text='Address:-',font=('arial black',20,"bold",'underline'),fg='black',bg='coral')
    c.place(x=50,y=400)
    e3=Entry(t,width=20)
    e3.place(x=250,y=420)
    d=Label(t,text='Phone:-',font=('arial black',20,"bold",'underline'),fg='black',bg='coral')
    d.place(x=50,y=500)
    e4=Entry(t,width=20)
    e4.place(x=250,y=520)
    f=Label(t,text='Email id:-',font=('arial black',20,"bold",'underline'),fg='black',bg='coral')
    f.place(x=50,y=600)
    e5=Entry(t,width=20)
    e5.place(x=250,y=600)
    g=Label(t,text='Dept id:-',font=('arial black',20,"bold",'underline'),fg='black',bg='coral')
    g.place(x=550,y=300)
    e6=Entry(t,width=20)
    e6.place(x=750,y=320)
    h=Label(t,text='Date of join:-',font=('arial black',20,"bold",'underline'),fg='black',bg='coral')
    h.place(x=550,y=400)
    e7=Entry(t,width=20)
    e7.place(x=750,y=420)
    i=Label(t,text='CTC:-',font=('arial black',20,"bold",'underline'),fg='black',bg='coral')
    i.place(x=550,y=500)
    e8=Entry(t,width=20)
    e8.place(x=750,y=520)
    j=Label(t,text='Remark:-',font=('arial black',20,"bold",'underline'),fg='black',bg='coral')
    j.place(x=550,y=600)
    e9=Entry(t,width=20)
    e9.place(x=750,y=620)
    b1=Button(t,text='Save',bd=10,width=15,fg='black',bg='coral',font=('arial black',15,"bold",'italic'),command=savedata)
    b1.place(x=100,y=670)
    b2=Button(t,text='Check',bd=5,width=15,fg='black',bg='coral',font=('arial black',10,"bold",'italic'),command=checkdata)
    b2.place(x=750,y=200)
    b3=Button(t,text='Mail',bd=10,width=15,fg='black',bg='white',font=('arial black',15,"bold",'italic'),command=sendgmail)
    b3.place(x=400,y=670)
    b4=Button(t,text='Close',bd=5,width=15,fg='black',bg='white',font=('arial black',15,"bold",'italic'),command=close)
    b4.place(x=700,y=670)
    t.mainloop()