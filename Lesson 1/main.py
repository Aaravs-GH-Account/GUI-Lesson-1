from tkinter import *

#create output screen(screen,title,dimensions,background color)
root = Tk()
root.title("My First App")
root.geometry("300x300")
root.config(background="blue")

#creating the button
click_btn=Button(root,text="Click the Button",background='orange',foreground="black",bd=10,command= root.destroy)
#put button on screen
click_btn.pack(side="bottom")

root.mainloop()