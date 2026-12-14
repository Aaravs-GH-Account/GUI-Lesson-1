from tkinter import *

root=Tk()
root.title("Book Inventory")
root.geometry('500x300')
root.config(background='green')

def starting_widgets_draw():
    name_entry=Entry(root,width=30)
    author_entry=Entry(root,width=30)
    price_entry=Entry(root,width=30)
    
    name_entry.place(x=200,y=55)
    author_entry.place(x=200,y=125)
    price_entry.place(x=200,y=195)

    name_label=Label(root,text='Book Title:',font=('Arial',16,"bold"))
    author_label=Label(root,text='Author:',font=('Arial',16,'bold'))
    price_label=Label(root,text="Price:",font=("Arial",16,"bold"))

    name_label.place(x=50,y=50)
    author_label.place(x=50,y=120)
    price_label.place(x=50,y=190)

def draw_entry_boxes():
    name_entry=Entry(root,width=30)
    author_entry=Entry(root,width=30)
    price_entry=Entry(root,width=30)

    name_entry.place(x=200,y=55)
    author_entry.place(x=200,y=125)
    price_entry.place(x=200,y=195)

    print('Book Saved!')

save_btn=Button(root,text='Submit',background='orange',foreground='black',bd=7.5,command=draw_entry_boxes)
save_btn.place(x=225,y=260)

starting_widgets_draw()
root.mainloop()