import tkinter
from tkinter import *
from adminuser import*
def introduction():
    t = tkinter.Tk()
    t.title("Welcome Template")
    t.geometry("900x900")
    
    b = Canvas(t, width=850, height=800, bg="olive drab", highlightthickness=0)
    b.place(x=10, y=100)
    a=Label(t,text='INTRODUCTION :----)',font=('Arial Black',40,'bold'))
    a.place(x=50,y=20)
    
    b=Label(t,text='[We are building a software in which,',bg='olive drab',font=('comic sans ms',20,'bold'))
    b.place(x=50,y=100)
    c=Label(t,text='whenever any employee joins the company,',bg='olive drab',font=('comic sans ms',20,'bold'))
    c.place(x=50,y=150)
    d=Label(t,text='their salary payslip is automaticlly generated ',bg='olive drab',font=('comic sans ms',20,'bold'))
    d.place(x=50,y=200)
    e=Label(t,text='based on their leaves and then send to them via email,',bg='olive drab',font=('comic sans ms',20,'bold'))
    e.place(x=50,y=250)
    f=Label(t,text='In addition, we can send each employee an email,',bg='olive drab',font=('comic sans ms',20,'bold'))
    f.place(x=50,y=300)
    g=Label(t,text='containing their date of joining and department details.]',bg='olive drab',font=('comic sans ms',20,'bold'))
    g.place(x=50,y=350)
    h=Label(t,text='Welcome our Company :-',bg='white',font=('comic sans ms',25,'bold'))
    h.place(x=50,y=500)
    i=Label(t,text='INFO TECH',bg='white',font=('algerian',25,'bold','italic'))
    i.place(x=480,y=550)
    b1=Button(t,text='Get Start',bd=10,width=15,fg='white',bg='black',font=('broadway',15,"bold"),command=lambda:[t.destroy(),adminuser()])
    b1.place(x=400,y=650)
    
    t.mainloop()