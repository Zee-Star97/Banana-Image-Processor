#adding the necessary modules 
import os
import tkinter as tk
from tkinter import filedialog

#Creating the GUI window
window = tk.Tk()

#Customising the window
window.geometry('600x400')
window.resizable(True, True)
window.title('Image Processor')


#Creating a function for the first button - used to request a file from user
def browse_file():
    hidden_window = tk.Tk()
    hidden_window.withdraw()

    #Stores the given file path for later access
    file_path = filedialog.askopenfilename()
    
    #Prevents trying to print file path if user cancels
    if not file_path:
        return

    #Testing that the file path can be successfully retrieved
    print(f"Selected file: {file_path}")


#Creating the button for file selection
file_button = tk.Button(text="Click me!", width=20, height=3, command= browse_file)
file_button.place(relx=0.5, rely=0.5, anchor="center")



window.mainloop()
