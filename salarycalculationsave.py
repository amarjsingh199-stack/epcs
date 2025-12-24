import tkinter
import pymysql
from tkinter import*
from tkinter import ttk
from tkinter import messagebox
def showsalarycalculationsave():
        
    import html
    import datetime
    import smtplib
    from email.mime.multipart import MIMEMultipart
    from email.mime.text import MIMEText
    t=tkinter.Tk()
    t.geometry('800x800')
    t.title('Save')
    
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
    def showmonth():
        
        d=datetime.datetime.now()
        s=d.month
        if s==1:
            e2.insert(0,"jan")
        if s==2:
            e2.insert(0,"Feb")
        if s==3:
            e2.insert(0,"Mar")
        if s==4:
            e2.insert(0,"Apr")    
        if s==5:
            e2.insert(0,"May")
        if s==6:
            e2.insert(0,"jun")
        if s==7:
            e2.insert(0,"Jul")
        if s==8:
            e2.insert(0,"Aug") 
        if s==9:
            e2.insert(0,"Sept")
        if s==10:
            e2.insert(0,"Oct")
        if s==11:
            e2.insert(0,"Nov")
        if s==12:
            e2.insert(0,"Dec") 
    
    def sendgmail():
        from_address = "amarjsingh199@gmail.com"
        to_address = e5.get()
        
        # Create message container - the correct MIME type is multipart/alternative.
        msg = MIMEMultipart('alternative')
        msg['Subject'] = 'Application of joining'
        msg['From'] = from_address
        msg['To'] = to_address
        
        # Create the message (HTML).
        html = " no.of present  :"+e3.get()+"<br>"+"amt to be paid:"+e4.get()
        
        # Record the MIME type - text/html.
        part1 = MIMEText(html, 'html')
        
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
    
    def checkdata():
        db=pymysql.connect(host='localhost',user='root',password='root',database='epcs')
        cur=db.cursor()
        xa=int(e1.get())
        sql="select count(*) from salarycalculation where staffid=%d"%(xa)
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
        xb=e2.get()
        xc=int(e3.get())
        xd=int(e4.get())
        
        sql="insert into salarycalculation values('%d','%s','%d','%d')" %(xa,xb,xc,xd)
        cur.execute(sql)    
        db.commit()
        messagebox.showinfo('Hi','saved')
        db.close()
        e1.delete(0,100)    
        e2.delete(0,100)
        e3.delete(0,100)
        e4.delete(0,100)
    
    head=Label(t,text='SALARY CALCULATE SAVE DATA',font=('impect',30 ,"bold",'underline'),fg='black',bg='sky blue')
    head.place(x=500,y=10) 
    
    
    mes=Label(t,text='',bg='sky blue',font=('comic sans ms',30,'underline','italic'))
    mes.place(x=950,y=200)
    
    
    a=Label(t,text='Staffid:-',font=('arial black',20,"bold",'underline'),fg='black',bg='sky blue')
    a.place(x=450,y=140)
    e1=ttk.Combobox(t)
    e1.place(x=650,y=150)
    filldata()
    
    b=Label(t,text='Month:-',font=('arial black',20,"bold",'underline'),fg='black',bg='sky blue')
    b.place(x=100,y=250)
    e2=Entry(t,width=25)
    e2.place(x=300,y=270)
    showmonth()
    c=Label(t,text='No of Present:-',font=('arial black',20,"bold",'underline'),fg='black',bg='sky blue')
    c.place(x=100,y=450)
    e3=Entry(t,width=25)
    e3.place(x=400,y=470)
    d=Label(t,text='Amount To Be Paid:-',font=('arial black',20,"bold",'underline'),fg='black',bg='sky blue')
    d.place(x=600,y=250)
    e4=Entry(t,width=25)
    e4.place(x=990,y=270)
    d=Label(t,text='Email ID:-',font=('arial black',20,"bold",'underline'),fg='black',bg='sky blue')
    d.place(x=690,y=450)
    e5=Entry(t,width=25)
    e5.place(x=990,y=470)
             
             
             
    
    b1=Button(t,text='Save',bd=10,width=15,fg='black',bg='sky blue',font=('arial black',15,"bold",'italic'),command=savedata)
    b1.place(x=50,y=570)
    b2=Button(t,text='Check',bd=5,width=15,fg='black',bg='sky blue',font=('arial black',10,"bold",'italic'),command=checkdata)
    b2.place(x=750,y=200)
    b3=Button(t,text='Send Mail',bd=10,width=15,fg='black',bg='sky blue',font=('arial black',15,"bold",'italic'),command=sendgmail)
    b3.place(x=350,y=570)
    b4=Button(t,text='Close',bd=5,width=10,fg='black',bg='white',font=('arial black',15,"bold",'italic'),command=close)
    b4.place(x=600,y=570)
    t.mainloop()
