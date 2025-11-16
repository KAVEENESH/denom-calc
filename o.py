from tkinter import *
from tkinter import messagebox
from PIL import Image,ImageTk
a=Tk()
a.title('calculator')
a.geometry('600x500')
a.configure(bg='light blue')
b=Image.open('OIP (2).webp')
b=b.resize((300, 300))
c=ImageTk.PhotoImage(b)
d=Label(a,image=c,bg='light blue')
l=Label(a,text='hello ready to calculate',bg='light blue')
l.place(relx=0.5,y=340,anchor=CENTER)
def msg():
    d=messagebox.showinfo('calculator','are you ready to proceed')
    if d=='ok':
        topwin()
e=Button(a,text='ok time to calculate',command=msg,bg='light grey',fg='white')
e.place(x=240,y=360)
def topwin():
    t=Toplevel()
    t.title('denomination calculator')
    t.configure(bg='light grey')
    t.geometry('600x350+50+50')
    f=Label(t,text='denominate',bg='light grey',fg='white')
    g=Entry(t)
    h=Label(t,text='number of notes for denomination',bg='light grey',fg='white')
    i=Label(t,text='2000')
    j=Label(t,text='500')
    k=Label(t,text='100')
    l=Entry(t)
    m=Entry(t)
    n=Entry(t)
    def calc():
        try:
            global amount
            amount=int(g.get())
            n2000=amount//2000
            amount %=2000
            n500=amount//500
            amount %=500
            n100=amount//100
            amount %=100
            l.delete(0,END)
            m.delete(0,END)
            n.delete(0,END)
            l.insert(END,str(n2000))
            m.insert(END,str(n500))
            n.insert(END,str(n100))
        except ValueError:
           messagebox.showerror('ENTER!!!','enter valid number')
    o=Button(t,text='calculate',command=calc)
    h.place(x=230,y=50)
    g.place(x=200,y=80)
    o.place(x=240,y=120)
    f.place(x=140,y=170)
    i.place(x=180,y=200)
    j.place(x=180,y=230)
    k.place(x=180,y=260)
    l.place(x=270,y=200)
    m.place(x=270,y=230)
    n.place(x=270,y=260)
    t.mainloop()
a.mainloop()