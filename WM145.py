#adding the necessary modules 
import os
import tkinter as tk

#Creating the GUI window
window = tk.Tk()

window.geometry('600x400')
window.resizable(True, True)
window.title('Image Processor')

def handle_click(event):
    print("The button was clicked!")

button = tk.Button(text="Click me!", width=20, height=3)
button.place(relx=0.5, rely=0.5, anchor="center")

button.bind("<Button-1>", handle_click)

window.mainloop()
