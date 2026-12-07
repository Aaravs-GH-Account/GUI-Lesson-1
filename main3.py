from tkinter import *

root=Tk()
root.title("Traffic Light Buttons")
root.geometry('137x400')
root.config(background='green')

green_btn=Button(root,text="Go!",background='green',foreground='black',bd=5,command=root.destroy)
yellow_btn=Button(root,text='Slow Down!',background='yellow',foreground='black',bd=5,command=root.destroy)
red_btn=Button(root,text='Stop!',background='red',foreground='black',bd=5,command=root.destroy)

green_btn.place(x=50,y=100)
yellow_btn.place(x=30,y=200)
red_btn.place(x=40,y=300)

traffic=Label(root,text='Traffic Lights',font=('Arial',16,'bold'))
traffic.place(x=0,y=0)
root.mainloop()