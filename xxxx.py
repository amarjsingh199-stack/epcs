import tkinter
import pymysql
from tkinter import*
from tkinter import ttk
from tkinter import messagebox
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
import random
import time
t=tkinter.Tk()
t.geometry('800x800')

z=Canvas(t,width=800,height=800,bg='orange')
z.place(x=20,y=20)
z=Canvas(t,bg='orange')
z.pack(fill='both',expand=True)

def sendgmail():
    from_address = "shreyagupta0931@gmail.com"
    to_address = e1.get()     # Email entered only once
    
    # Email message
    msg = MIMEMultipart('alternative')
    msg['Subject'] = "OTP"
    msg['From'] = from_address
    msg['To'] = to_address
    
    # OTP Generate (same as your logic)
    r = str(round(random.random() * 19000))
    Text = "Your OTP is " + r

    # Email Body
    part1 = MIMEText(Text, 'html')
    msg.attach(part1)
    
    # Gmail login (same as your code)
    username = 'shreyagupta0931@gmail.com'
    password = 'aycntzjcmwqyazwk'

    # Sending Email
    server = smtplib.SMTP('smtp.gmail.com', 587)
    server.ehlo()
    server.starttls()
    server.login(username, password)
    server.sendmail(from_address, to_address, msg.as_string())
    server.quit()

    messagebox.showinfo('Success', 'OTP Sent Successfully!')

    # Save OTP in file
    with open('emailotp.txt', 'w') as f:
        f.write(e1.get() + '\t' + r)

    messagebox.showinfo('Success', 'OTP Saved Successfully')


# ---------------- VERIFY OTP FUNCTION ----------------
def verify():
    f = open('emailotp.txt', 'r')
    s = f.read()
    m = s.split()
    
    # Same verification logic
    if m[0] == e1.get() and m[1] == e2.get():
        messagebox.showinfo('hi', 'verified')
    else:
        messagebox.showinfo('Error', 'Failed to verify')

    def savedata() :
        db=pymysql.connect(host='localhost',user='root',password='root',database='epcs')
        cur=db.cursor()
        xa=int(e1.get())
        xb=e2.get()
        xc=e3.get()
        xd=int(e4.get())
        sql="insert into attendancedata values(%d,'%s','%s',%d)"%(xa,xb,xc,xd)
        cur.execute(sql)
        db.commit()
        messagebox.showinfo('Hi','Saved')
        db.close()
        e1.delete(0,100)
        e2.delete(0,100)
        e3.delete(0,100)
        e4.delete(0,100)

a=Label(t,text='Staffid',font=("Georgia",20),bg="orange",)
a.place(x=50,y=100)
e1=Entry(t,width=30)
e1.place(x=250,y=100)

b=Label(t,text='leaveid',font=("Georgia",20),bg="orange",)
b.place(x=50,y=150)
e2=Entry(t,width=30)
e2.place(x=250,y=160)

c=Label(t,text='Month',font=("Georgia",20),bg="orange",)
c.place(x=50,y=200)
e3=Entry(t,width=30)
e3.place(x=250,y=210)

d=Label(t,text='no.of day',font=("Georgia",20),bg="orange",)
d.place(x=50,y=250)
e4=Entry(t,width=30)
e4.place(x=250,y=260)

e=Label(t, text='Email ID:',font=("Georgia",20),bg="orange",)
e.place(x=50, y=300)
e1 = Entry(t, width=30)
e1.place(x=250, y=310)

f=Label(t, text='Enter OTP:',font=("Georgia",20),bg="orange",)
f.place(x=50, y=350)
e2 = Entry(t, width=30)
e2.place(x=250, y=360)

head=Label(t,text='Leave Save Data',font=('arial',24 ,"bold",'underline','italic'),fg='darkblue',bg='orange')
head.place(x=100,y=10)
head.place(relx=0.4, y=10, anchor='n')

b1=Button(t,text='Save',font=("Georgia",12), bg="darkblue", fg="white", width=20,command=savedata)
b1.place(x=50,y=550)
b2=Button(t, text='Send OTP',font=("Georgia",12), bg="darkblue", fg="white", width=20,command=sendgmail)
b2.place(x=250, y=550)
b3=Button(t, text='Verify OTP',font=("Georgia",12), bg="darkblue", fg="white", width=20, command=verify)
b3.place(x=450, y=550)

t.mainloop()