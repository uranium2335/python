from tkinter import *

count = 0

#function
def click():
    global count
    count+=1
    label.config(text=count)

# window set-up
window = Tk()

# button
button = Button(window,text='click me !!!!!')
button.config(command=click)
button.config(font=("ink free", 50,"bold"))

# inactive colour
button.config(bg="#ed1313")
button.config(fg="#7ea334")

# active colour
button.config(activebackground="#345fa3")
button.config(activeforeground="#a34334")

# add counted number
label = Label(window,text=count)
label.config(font=('Monospace',50,'bold'))
label.pack()

image = PhotoImage(file=r"C:\Users\chido\OneDrive\Desktop\pythonProject\zNOTE\images\pepe_meme.png")
button.config(image=image)
# were it puts the picture
button.config(compound='top')


button.pack()

# mail loop
window.mainloop()
