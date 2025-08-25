from tkinter import *
window=Tk()
window.title("lenght converter")
window.geometry("500x400")

label=Label(text="This is a lenght convertor app",fg="white",bg="blue")
label.pack()
add1=Label(text="Enter lenght in inches")
add1.pack()
a=Entry()
a.pack()

def Display():
    n=int(a.get())
    m=n*2.54
    msg=f"The new lenght in centimeters is {m}"
    text.insert(END,msg)

button=Button(text="click me",command=Display)
button.pack()

text=Text()
text.pack()
window.mainloop()