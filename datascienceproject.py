import tkinter
from tkinter import *
from tkinter import messagebox
import pymysql
from tkinter import PhotoImage
import matplotlib.pyplot as plt
t=tkinter.Tk()
t.geometry('600x600')
def makebarchart():
    names=[]
    bills=[]
    db=pymysql.connect(host='localhost',user='root',password='root',database='batch23')
    sql="select customer, bill from billingdata"
    cur=db.cursor()
    cur.execute(sql)
    data=cur.fetchall()
    for res in data:
        names.append(res[0])
        bills.append(res[1])
    db.close()
    plt.bar(names,bills)
    plt.savefig('billsbar.png')
    plt.show()
    messagebox.showinfo('HI','Bar Chart Done')
    img=PhotoImage(file='billsbar.png')
    h.config(image=img)
    h.image=img
def makelinechart():
    names=[]
    bills=[]
    db=pymysql.connect(host='localhost',user='root',password='root',database='batch23')
    sql="select customer, bill from billingdata"
    cur=db.cursor()
    cur.execute(sql)
    data=cur.fetchall()
    for res in data:
        names.append(res[0])
        bills.append(res[1])
    db.close()
    plt.plot(names,bills)
    plt.savefig('billsline.png')
    plt.show()
    messagebox.showinfo('HI','Line Chart Done')
    img=PhotoImage(file='billsline.png')
    h.config(image=img)
    h.image=img
def makepiechart():
    names=[]
    bills=[]
    db=pymysql.connect(host='localhost',user='root',password='root',database='batch23')
    sql="select item,sum(bill) from billingdata group by item"
    cur=db.cursor()
    cur.execute(sql)
    data=cur.fetchall()
    for res in data:
        names.append(res[0])
        bills.append(res[1])
    db.close()
    plt.pie(bills,labels=names)
    plt.savefig('billspie.png')
    plt.show()
    messagebox.showinfo('HI','Pie Chart Done')
    img=PhotoImage(file='billspie.png')
    h.config(image=img)
    h.image=img

b=Button(t,text='Bar Chart',command=makebarchart)
b.place(x=100,y=100)    
b1=Button(t,text='Line Chart',command=makelinechart)
b1.place(x=200,y=100)
b2=Button(t,text='Pie Chart',command=makepiechart)
b2.place(x=300,y=100)
h=Label(t,text='Chart Here')
h.place(x=400,y=100)

t.mainloop()
