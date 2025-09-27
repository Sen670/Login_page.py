from tkinter import *

root = Tk()
root.geometry = ('500x600')
root.configure(bg="lightblue")

Username = Entry(root,width=50).place(x=250,y=100)
label_Username = Label(root,text="Username").place(x=125,y=100)
Password = Entry(root,width=50).place(x=250,y=200)
label_Password = Label(root,text="Password").place(x=125,y=200)

Cancel = Button(root,text="Cancel",bd=5,command=root.destroy).place(x=400,y=300)


root.mainloop()


