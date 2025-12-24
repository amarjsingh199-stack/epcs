import tkinter
from tkinter import *
from introduction import*
from tkinter import PhotoImage
t=tkinter.Tk()
t.title("Welcome Template")
t.geometry("900x900")
b = Canvas(t, width=850, height=800, bg="khaki", highlightthickness=0)
b.place(x=10, y=100)
b=Canvas(t,bg='khaki')
a=Label(t,text='Welcome !',font=('Arial Black',40,'bold'))
a.place(x=450,y=20)
a2=Label(t,text='TO  EPCS PROJECT',font=('Baskerville Old Face',25),bg='WHITE')
a2.place(x=50,y=110)
a3=Label(t,text=' DEVELOPED USING PYTHON&TKINTER  ',font=('Baskerville Old Face',25),bg='WHITE')
a3.place(x=50,y=160)
a4=Label(t,text='BRINGING SIMPLICITY AND EFFICIENCY TOGETHER ',font=('Baskerville Old Face',20),bg='WHITE')
a4.place(x=50,y=220)
a5=Label(t,text='INSTITUTE :--->',font=('Yu Gothic UI Semilight',35,'bold'),bg='khaki')
a5.place(x=50,y=280)
a6=Label(t,text='E-GAIN',font=('ALGERIAN',35,'bold'),bg="khaki",fg='BLUE')
a6.place(x=450,y=280)
a6=Label(t,text='(ARORA SIR)',font=('Dubai Light',20,"bold"),bg='khaki',fg='BLACK')
a6.place(x=650,y=280)
a7=Label(t,text="DEVELOPED BY :-",font=('Aptos Narrow',30,'bold'),bg="khaki")
a7.place(x=50,y=400)



a8=Label(t,text="AMARJEET",font=('comic sans ms',30,),bg='khaki')
a8.place(x=50,y=490)


a9=Label(t,text="AMAN",font=('comic sans ms',30,),bg='khaki')
a9.place(x=50,y=540)


a10=Label(t,text="AYUSH",font=('comic sans ms',30,),bg='khaki')
a10.place(x=50,y=590)

a11=Label(t,text="SHEKHAR",font=('comic sans ms',30,),bg='khaki')
a11.place(x=50,y=640)


b2=Button(t,text=' Go-> -> ->',bd=10,width=15,bg='violet',font=("verdana",12,"bold"),command=lambda:[t.destroy(),introduction()])
b2.place(x=600,y=700)


img=PhotoImage(file='prj.png')
kp=Label(t,image=img)
kp.config(image=img)
kp.place(x=500,y=450)


t.mainloop()
