import tkinter
import pymysql
from tkinter import*
from tkinter import ttk
from tkinter import messagebox
def showleaveapplicationsave():
        
    import datetime
    import smtplib
    from email.mime.multipart import MIMEMultipart
    from email.mime.text import MIMEText
    import random
    t=tkinter.Tk()
    t.geometry('800x800')
    t.title('Save')
    
    l=Canvas(t,height=750,width=750,bg='orange')
    l.place(x=20,y=20)
    l=Canvas(t,bg='orange')
    l.pack(fill='both',expand=True)
    
    def sendgmail():
        from_address = "amarjsingh199@gmail.com"
        to_address = e5.get()
        
        # Create message container - the correct MIME type is multipart/alternative.
        msg = MIMEMultipart('alternative')
        msg['Subject'] = "OTP"
        msg['From'] = from_address
        msg['To'] = to_address
        
        # Create the message (HTML).
        r=random.random()*19000
        s=str(round(r))
        Text = "Your OTP is"+s
        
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
        messagebox.showinfo('Hi','OTP send')
        f=open('emailotp.txt','w')
        f.write(e5.get()+"\t"+s)
        f.close()
        messagebox.showinfo('Hi','OTPSaved') 
    
    
    def verify():
        f=open('emailotp.txt','r')
        s=f.read()
        m=s.split()
        if m[0]==e5.get()and m[1]==e6.get():
            messagebox.showinfo('hi','verifyed')
            db=pymysql.connect(host='localhost',user='root',password='root',database='epcs')
            cur=db.cursor()
            
            xa=int(e1.get())
            xb=int(e2.get())
            xc=e3.get()
            xd=int(e4.get())
            
            sql="insert into leaveapplication values('%d','%d','%s','%d')" %(xa,xb,xc,xd)
            cur.execute(sql)    
            db.commit()
            messagebox.showinfo('Hi','saved')
            db.close()
            e1.delete(0,100)    
            e2.delete(0,100)
            e3.delete(0,100)
            e4.delete(0,100)
        else:
            messagebox.showinfo('hi','not verifyed')
     
    
    def close():
        t.destroy()
    
    
    
    def filldata():
        db=pymysql.connect( host='localhost',user='root',password='root',database='epcs')
        cur=db.cursor()
        lt=[]
        sql="select staffid from leaveapplication"
        cur.execute(sql)
        data=cur.fetchall()
        for res in data:
            lt.append(res[0])
            e1['values']=lt
    
    def showmoth():
        
        d=datetime.datetime.now()
        s=d.month
        if s==1:
            e3.insert(0,"jan")
        if s==2:
            e3.insert(0,"Feb")
        if s==3:
            e3.insert(0,"Mar")
        if s==4:
            e3.insert(0,"Apr")    
        if s==5:
            e3.insert(0,"May")
        if s==6:
            e3.insert(0,"jun")
        if s==7:
            e3.insert(0,"Jul")
        if s==8:
            e3.insert(0,"Aug") 
        if s==9:
            e3.insert(0,"Sept")
        if s==10:
            e3.insert(0,"Oct")
        if s==11:
            e3.insert(0,"Nov")
        if s==12:
            e3.insert(0,"Dec")
    
    
    
    
    def checkdata():
        db=pymysql.connect(host='localhost',user='root',password='root',database='epcs')
        cur=db.cursor()
        xa=int(e1.get())
        sql="select count(*) from leaveapplication where staffid=%d" %(xa)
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
        xc=e3.get()
        xd=int(e4.get())
        
        sql="insert into leaveapplication values('%d','%d','%s','%d')" %(xa,xb,xc,xd)
        cur.execute(sql)    
        db.commit()
        messagebox.showinfo('Hi','saved')
        db.close()
        e1.delete(0,100)    
        e2.delete(0,100)
        e3.delete(0,100)
        e4.delete(0,100)
        
    
    head=Label(t,text='LEAVEAPPLICATION SAVE DATA',font=('impect',30 ,"bold",'underline'),fg='black',bg='orange')
    head.place(x=500,y=10) 
    mes=Label(t,text='',bg='orange',font=('arial',25,'underline','italic'))
    mes.place(x=650,y=300)
    
    
    
    mes=Label(t,text='',bg='orange',font=('arial',20,'underline','italic'))
    mes.place(x=950,y=200)
    a=Label(t,text='Staffid:-',font=('arial black',20,"bold",'underline'),fg='black',bg='orange')
    a.place(x=450,y=140)
    e1=ttk.Combobox(t)
    e1.place(x=650,y=150)
    filldata()
    b=Label(t,text='Leaveid:-',font=('arial black',20,"bold",'underline'),fg='black',bg='orange')
    b.place(x=100,y=250)
    e2=Entry(t,width=20)
    e2.place(x=350,y=270)
    c=Label(t,text='Month:-',font=('arial black',20,"bold",'underline'),fg='black',bg='orange')
    c.place(x=100,y=350)
    e3=Entry(t,width=20)
    e3.place(x=350,y=370)
    showmoth()
    d=Label(t,text='No of Days:-',font=('arial black',20,"bold",'underline'),fg='black',bg='orange')
    d.place(x=100,y=450)
    e4=Entry(t,width=20)
    e4.place(x=350,y=470)
    
    f=Label(t,text='Email ID:-',font=('arial black',20,"bold",'underline'),fg='black',bg='orange')
    f.place(x=600,y=350)
    e5=Entry(t,width=25)
    e5.place(x=800,y=370)
    g=Label(t,text='Email OTP:-',font=('arial black',20,"bold",'underline'),fg='black',bg='orange')
    g.place(x=600,y=450)
    e6=Entry(t,width=25)
    e6.place(x=800,y=470)
    
    
    
    b2=Button(t,text='Check',bd=5,width=15,fg='black',bg='orange',font=('arial black',10,"bold",'italic'),command=checkdata)
    b2.place(x=650,y=200)
    b3=Button(t,text='Send OTP',bd=5,width=10,fg='black',bg='orange',font=('arial black',15,"bold",'italic'),command=sendgmail)
    b3.place(x=300,y=570)
    b4=Button(t,text='Verify OTP& Save',bd=5,width=30,fg='black',bg='orange',font=('arial black',15,"bold",'italic'),command=verify)
    b4.place(x=500,y=570)
    b5=Button(t,text='Close',bd=5,width=10,fg='black',bg='white',font=('arial black',15,"bold",'italic'),command=close)
    b5.place(x=300,y=670)
    t.mainloop()