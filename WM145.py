#adding the necessary modules 
import os
import tkinter as tk
from tkinter import filedialog
from PIL import Image, ImageTk

#Creating the GUI window
window = tk.Tk()

#Customising the window
window.title("Image Processing Tool")
window.geometry("900x500")
window.rowconfigure(0, minsize=800, weight=1)
window.columnconfigure(1, minsize=800, weight=1)

#Making frames for the different components
image_frame = tk.Frame(window, relief=tk.RAISED, bd=2)
frm_buttons = tk.Frame(window, relief=tk.RAISED, bd=2)
frm_buttons.grid(row=0, column=0, sticky="ns")
image_frame.grid(row=0, column=1, sticky="nsew")



#Making the command for the file retrieval button
def browse_file():
    hidden_window = tk.Tk()
    hidden_window.withdraw()

    #Stores the given file path for later access
    file_path = filedialog.askopenfilename(
        title = "Select an image file",
        filetypes = (("Image files", "*.jpg *jpeg *.png"), ("All files", "*.*"))
    )
    

    #Prevents trying to print file path if user cancels
    if not file_path:
        return

    #Testing that the file path can be successfully retrieved
    print(f"Selected file: {file_path}")

#Making the buttons
btn_open = tk.Button(frm_buttons, text="Open", command=browse_file)
btn_save = tk.Button(frm_buttons, text="Save As...")

#Customising buttons
btn_open.grid(row=0, column=0, sticky="ew", padx=5, pady=5)
btn_save.grid(row=1, column=0, sticky="ew", padx=5)

original_photo_path = tk.PhotoImage(file='C://Users\zeesh\Pictures\Screenshots\Screenshot 2025-01-11 214114.png')
original_photo = tk.Label(image_frame, image=original_photo_path)
original_photo.pack()


window.mainloop()
