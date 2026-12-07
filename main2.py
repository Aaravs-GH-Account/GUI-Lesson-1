from tkinter import *

root=Tk()
root.title("Other Widgets")
root.geometry("500x400")
root.config(background='blue')

user_label=Label(root, text="Username",font=('Arial', 16, "bold"))
#place widget wherever you want with .place()
user_label.place(x=50,y=50)

user_entry= Entry(root,width=30)
user_entry.place(x=200,y=55)

pass_label=Label(root,text="Password",font=('Arial', 16, "bold"))
pass_label.place(x=50,y=120)

pass_entry=Entry(root,width=30,show='*')
pass_entry.place(x=200,y=125)

submit_btn=Button(root,text="Submit",background="orange",foreground="black",bd=7.5,command=root.destroy)
submit_btn.place(x=200, y=175)
root.mainloop()