import tkinter
from tkinter import*
from tkinter import ttk
import random
from captcha.image import ImageCaptcha
from tkinter import PhotoImage
from tkinter import messagebox
t=tkinter.Tk()
t.geometry('800x800')
t.title('login')
cap=''
def  gencap():
    global cap
    img=ImageCaptcha(height=150,width=150)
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
    if e1.get()=="test" and e2.get()=='123' and e3.get()==cap:
        messagebox.showinfo('Hi','Verified')
    else:
        messagebox.showinfo('Hi','Not Verified')
    

a=Label(t,text='login')
a.place(x=50,y=20)
e1=Entry(t,width=20)
e1.place(x=450,y=20)
b=Label(t,text='password')
b.place(x=50,y=60)
e2=Entry(t,width=20)
e2.place(x=450,y=60)
msg=Label(t,text='here')
msg.place(x=300,y=300)


d=Label(t,text='type captcha')
d.place(x=50,y=400)
e3=Entry(t,width=20)
e3.place(x=450,y=400)

bt=Button(t,text='show captcha',command=gencap)
bt.place(x=50,y=200)
bt=Button(t,text="verify",command=verify)
bt.place(x=100,y=600)


t.mainloop()