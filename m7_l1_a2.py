from tkinter import *
from datetime import date

window = Tk()
window.title('My First GUI')
window.geometry('400x300')

lbl = Label(text='Hey There! Welcome to my first GUI application.', fg = '#BB000E', bg = '#28282B', height = 5, width =100)

lbl2 = Label(text = 'Enter your name:')

name_entry = Entry()

text_box = Text(height = 5, width = 50)

def display():
    name = name_entry.get()

    global message
    message = "Welcome to the Application! \n Today's date is: " + str(date.today()) 
    greet = "Hello " + name + "! Hope you have a great day!"

    text_box.insert(END, greet + "\n"+ message)

btn = Button(text = 'Begin', command = display, fg = '#90EE90', bg = '#28282B', height = 2, width = 10)

lbl.pack()
lbl2.pack()
name_entry.pack()
btn.pack()
text_box.pack()

window.mainloop()