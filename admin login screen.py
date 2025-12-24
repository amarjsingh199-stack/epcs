import tkinter
import time
from tkinter import *
from tkinter import ttk
from tkinter import messagebox
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
import random
t = tkinter.Tk()

t.geometry('600x600')
t.title('Admin Login')


def sendgmail():
    from_address = "amarjsingh199@gmail.com"
    to_address = e3.get()
    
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
    f.write(e1.get()+"\t"+s)
    f.close()
    messagebox.showinfo('Hi','OTPSaved') 




def exit():
    t.destroy()
    
    
def login():
    loginid = e1.get()
    password = e2.get()

    if loginid == "admin" and password == "1234":
        t.destroy()
        
    else:
        messagebox.showerror("Login Failed", "Invalid username or password")

    def Verify():
        xd=e4.get()
        f=open('emailotp.txt','r')
        s=f.read()
        data=s.split()
        if xa=='admin'and xb=='1234' and xc==data[0] and xd==data[1]:
            messagebox.showinfo('Hi','OTP Match')
        else:
            messagebox.showinfo('Hi','Wrong OTP')


z = Canvas(t, width=600, height=600, bg='light grey', highlightthickness=0)
z.place(x=0, y=0)
box_bg = Canvas(t, width=500, height=500, bg="grey", highlightbackground="black", highlightthickness=3)
box_bg.place(x=50, y=50)

a = Label(t, text='Admin ID', font=('Arial', 12, 'bold'), bg='white')
a.place(x=70, y=100)
e1 = Entry(t, width=25, font=('Arial',12))
e1.place(x=170, y=102)

a = Label(t, text='Password', font=('Arial', 12, 'bold'), bg='white')
a.place(x=70, y=172)
e2 = Entry(t, width=25, font=('Arial',12),show='*')
e2.place(x=180, y=170)

b = Label(t, text='Email ID', font=('Arial', 12, 'bold'), bg='white')
b.place(x=70, y=250)
e3 = Entry(t, width=25, font=('Arial',12))
e3.place(x=170, y=252)


d = Label(t, text='OTP', font=('Arial', 12, 'bold'), bg='white')
d.place(x=70, y=320)
e4 = Entry(t, width=25, font=('Arial',12))
e4.place(x=170, y=322)


b1 = Button(t, text=' verify&Login', width=10,bd=10, bg='light grey', font=('Arial', 10, 'bold'),command=login)
b1.place(x=60, y=400)

b2 = Button(t, text='Send OTP',bd=10, width=15, bg='light grey', font=('Arial', 10, 'bold'),command=sendgmail)
b2.place(x=210, y=400)

b3 = Button(t, text='Close', width=12,bd=10, bg='light grey', font=('Arial', 10, 'bold'),command=exit)
b3.place(x=420, y=400)


t.mainloop()