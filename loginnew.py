import tkinter
from tkinter import*
from tkinter import ttk
import random
from captcha.image import ImageCaptcha
from tkinter import PhotoImage
from tkinter import messagebox
t=tkinter.Tk()
t.geometry('800x800')
t.title('Admin Login')

cap=''
def  gencap():
    global cap
    img=ImageCaptcha(height=50,width=150)
    r=round(random.random()*19000)
    cap=str(r)
    data=img.generate(cap)
    img.write(cap,'capone.png')
    x=PhotoImage(file='capone.png')
    msg.config(image=x)
    msg.image=x
    messagebox.showinfo('Hi','captcha Done')


def verify():
    global cap
    if e1.get()=="Amar" and e2.get()=='Amar@123' and e3.get()==cap:
        messagebox.showinfo('Hi','Verified')
    else:
        messagebox.showinfo('Hi','Not Verified')



def login():
        loginid = e1.get()
        password = e2.get()

        if loginid == "Amar" and password == "Amar@123":
            messagebox.showinfo('ok','valid')
            
        else:
            messagebox.showerror("Login Failed", "Invalid username or password")
        t.destroy()

def close():
        t.destroy()
        
        
        
z=Canvas(t,width=800,height=800,bg='skyblue')
z.place(x=20,y=20)
z=Canvas(t,bg='skyblue')
z.pack(fill='both',expand=True)

a=Label(t,text=' Login',  font=('Arial',12,'bold'),  bg='skyblue')
a.place(x=60,y=120)
e1=Entry(t,width=25)
e1.place(x=160,y=122)

b=Label(t,text='password',  font=('Arial',12,'bold'),  bg='skyblue')
b.place(x=60,y=170)
e2=Entry(t,width=25)
e2.place(x=160,y=172)

E=Label(t,text='Fill Captcha',  font=('Arial',12,'bold'),  bg='skyblue')
E.place(x=60,y=232)
e3=Entry(t,width=25)
e3.place(x=160,y=232)

msg=Label(t,text='here')
msg.place(x=450,y=150)

b1=Button(t,text='verify', width=10, bg='white',command=verify)
b1.place(x=200,y=350)
b2=Button(t,text='login',  width=15, bg='white',command=login)
b2.place(x=300,y=350)
b3=Button(t,text='close',  width=12, bg='white',command=close)
b3.place(x=450,y=350)
b4=Button(t,text='show captcha',  width=12, bg='white',command=gencap)
b4.place(x=80,y=350)

t.mainloop()