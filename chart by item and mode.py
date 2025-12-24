import tkinter
from tkinter import*
from tkinter import ttk
import random
import pymysql
from captcha.image import ImageCaptcha
from tkinter import PhotoImage
from tkinter import messagebox
import matplotlib.pyplot as plt
t=tkinter.Tk()
t.geometry('800x800')
t.title('chart')

def showitembarchart():
    db=pymysql.connect( host='localhost',user='root',password='root',database='epcs')
    cur=db.cursor()
    items=[]
    bills=[]
    sql="select item,sum(bill)from customerbilling group by item"
    cur.execute(sql)
    data=cur.fetchall()
    for res in data:
        items.append(res[0])
        bills.append(res[1])
    plt.bar(items,bills)
    plt.savefig('itembar.png')
    img=PhotoImage(file='itembar.png')
    d.config(image=img)
    d.image=img 
    
def showmodebarchart():
    db=pymysql.connect( host='localhost',user='root',password='root',database='epcs')
    cur=db.cursor()
    modes=[]
    bills=[]
    sql="select mode,sum(bill)from customerbilling group by mode"
    cur.execute(sql)
    data=cur.fetchall()
    for res in data:
        modes.append(res[0])
        bills.append(res[1])
    plt.bar(modes,bills)
    plt.savefig('modebar.png')
    img=PhotoImage(file='modebar.png')
    d.config(image=img)
    d.image=img    

def showitempiechart():
    db=pymysql.connect( host='localhost',user='root',password='root',database='epcs')
    cur=db.cursor()
    items=[]
    bills=[]
    sql="select item,sum(bill)from customerbilling group by item"
    cur.execute(sql)
    data=cur.fetchall()
    for res in data:
        items.append(res[0])
        bills.append(res[1])
    plt.pie(bills,labels=items)
    plt.savefig('itempie.png')
    img=PhotoImage(file='itempie.png')
    d.config(image=img)
    d.image=img 
    
def showmodepiechart():
    db=pymysql.connect( host='localhost',user='root',password='root',database='epcs')
    cur=db.cursor()
    modes=[]
    bills=[]
    sql="select mode,sum(bill)from customerbilling group by mode"
    cur.execute(sql)
    data=cur.fetchall()
    for res in data:
        modes.append(res[0])
        bills.append(res[1])
    plt.pie(bills,labels=modes)
    plt.savefig('modepie.png')
    img=PhotoImage(file='modepie.png')
    d.config(image=img)
    d.image=img     

def showchart():
    x=cb1.get()
    y=cb2.get()
    if x=='item' and y=='Bar':
        showitembarchart()
    if x=='mode' and y=='Bar':
        showmodebarchart()
    if x=='item' and y=='pie':
        showitempiechart()
    if x=='mode' and y=='pie':
        showmodepiechart()

a=Label(t,text='Category :-')
a.place(x=50,y=50)
cb1=ttk.Combobox(t)
cb1['values']=['item','mode']
cb1.place(x=150,y=50)
filldata()

b=Label(t,text='Chart :-')
b.place(x=50,y=100)
cb2=ttk.Combobox(t)
cb2['values']=['Bar','pie']
cb2.place(x=150,y=100)
filldata()

b1=Button(t,text='Show chart',command=showchart)
b1.place(x=50,y=150)

d=Label(t,text='Here')
d.place(x=300,y=150)


t.mainloop()