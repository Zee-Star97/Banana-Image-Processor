#adding the necessary modules 
import os
import tkinter as tk

#Creating the GUI window
window = tk.Tk()

#Customising the window
window.title("Image Processing Tool")
window.geometry("600x500")
window.rowconfigure(0, minsize=800, weight=1)
window.columnconfigure(1, minsize=800, weight=1)

#Making frames for the different components
image_frame = tk.Frame(window, relief=tk.RAISED, bd=2)
frm_buttons = tk.Frame(window, relief=tk.RAISED, bd=2)
frm_buttons.grid(row=0, column=0, sticky="ns")
image_frame.grid(row=0, column=1, sticky="nsew")

#Making the buttons
btn_open = tk.Button(frm_buttons, text="Open")
btn_save = tk.Button(frm_buttons, text="Save As...")

#Customising buttons
btn_open.grid(row=0, column=0, sticky="ew", padx=5, pady=5)
btn_save.grid(row=1, column=0, sticky="ew", padx=5)


window.mainloop()
