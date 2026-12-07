#Adding the necessary modules 
import tkinter as tk
import numpy as np
from tkinter import filedialog
from tkinter import messagebox
from PIL import Image, ImageTk, ImageFilter, ImageOps
from datetime import datetime

#Creating the GUI window
global window
window = tk.Tk()


#Customising the window
window.title("Image Processing Tool")
window.geometry("900x500")
window.rowconfigure(0, minsize=800, weight=1)
window.columnconfigure(1, minsize=800, weight=1)



#Making frames for the different components
global image_frame
image_frame = tk.Frame(window, relief=tk.RAISED, bd=2)
frm_buttons = tk.Frame(window, relief=tk.RAISED, bd=2)
frm_buttons.grid(row=0, column=0, sticky="ns")
image_frame.grid(row=0, column=1, sticky="nsew")

image_frame.columnconfigure(0, weight=1)
image_frame.columnconfigure(1, weight=1)
image_frame.columnconfigure(2, weight=1)

#Making the command for the file retrieval button
def browse_file():
    hidden_window = tk.Tk()
    hidden_window.withdraw()

    #Destroying any subwindows still open if user opens a new file
    for screen in window.winfo_children():
        if isinstance(screen, tk.Toplevel):
            screen.destroy()

    #Destroying any previous images if the user opens a new file
    for widget in image_frame.winfo_children():
        widget.destroy()

    #Stores the given file path for later access
    file_path = filedialog.askopenfilename(
        title = "Select an image file",
        filetypes = (("Image files", "*.jpg *jpeg *.png"), ("All files", "*.*"))
    )
    
    #Saves chosen file as a local image
    if file_path:
        image1 = Image.open(file_path)
        image2 = image1.resize((300, 400), Image.LANCZOS)
        photo1 = ImageTk.PhotoImage(image2)
    #Prevents trying to save file path if user cancels
    else:
        return

    original_photo_label = tk.Label(image_frame, image=photo1, text='Original Image', compound='top', height=600, width=300) #Creating an image frame for the first image
    original_photo_label.image = photo1
    original_photo_label.pack(side="left", padx=(25), pady=(25,300)) #Placing the image at relative height and width

    #Minimising the main window
    window.iconify()

    #Creating a new window for the image details form
    formwindow = tk.Toplevel(window)
    formwindow.title("Photo Details")
    formwindow.geometry("500x300")
    formwindow.resizable(False,False)


    #Organising rows and columns for inputs
    formwindow.rowconfigure(0, minsize=800)
    formwindow.columnconfigure(0, minsize=100)
    formwindow.columnconfigure(1, minsize=100)

    frm_labels = tk.Frame(formwindow, bd=2)
    frm_labels.grid(row=0, column=0, sticky="ns")

    #Creating and customising labels for each input
    lbl_Name = tk.Label(frm_labels, text="Name of Photo:", font=("Helvetica", 10), relief=tk.GROOVE)
    lbl_Date = tk.Label(frm_labels, text="Date photo was taken (dd/mm/yyyy):", font=("Helvetica", 10), relief=tk.GROOVE)
    lbl_Date2 = tk.Label(frm_labels, text="Date photo was submitted (dd/mm/yyyy):", font=("Helvetica", 10), relief=tk.GROOVE)
    lbl_Photographer = tk.Label(frm_labels, text="Name of Photographer:", font=("Helvetica", 10), relief=tk.GROOVE)
    lbl_Desc = tk.Label(frm_labels, text="Description of photo (Max 250 characters):", font=("Helvetica", 10), relief=tk.GROOVE)

    #Placing labels on window
    lbl_Name.grid(row=0, column=0, sticky="e", padx=5, pady=5)
    lbl_Date.grid(row=1, column=0, sticky="e", padx=5, pady=5)
    lbl_Date2.grid(row=2, column=0, sticky="e", padx=5, pady=5)
    lbl_Photographer.grid(row=3, column=0, sticky="e", padx=5, pady=5)
    lbl_Desc.grid(row=4, column=0, sticky="e", padx=5, pady=5)

    frm_entry = tk.Frame(formwindow, bd=2)
    frm_entry.grid(row=0, column=1, sticky="ns")

    #Creating text boxes for each input
    entry_Name = tk.Entry(frm_entry, relief=tk.RAISED)
    entry_Date = tk.Entry(frm_entry, relief=tk.RAISED)
    entry_Date2 = tk.Entry(frm_entry, relief=tk.RAISED)
    entry_Photographer = tk.Entry(frm_entry, relief=tk.RAISED)
    entry_Desc = tk.Entry(frm_entry, relief=tk.RAISED)

    #Placing text boxes on window
    entry_Name.grid(row=0, column=1, sticky="w", padx=5, pady=7)
    entry_Date.grid(row=1, column=1, sticky="w", padx=5, pady=7)
    entry_Date2.grid(row=2, column=1, sticky="w", padx=5, pady=7)
    entry_Photographer.grid(row=3, column=1, sticky="w", padx=5, pady=7)
    entry_Desc.grid(row=4, column=1, sticky="w", padx=5, pady=7)

    #Making an interactive command for a submit button
    def submit_function():

        #This section is the start of creating validity checking for each entry through using arrays for simplification
        Name_empty = True
        Date_empty = True
        Date2_empty = True
        Photographer_empty = True
        Desc_empty = True

        #These booleans will be used to specify the error message to be displayed based on why the validity check failed 
        allow_destroy_presence = False 
        allow_destroy_format = False

        #Creating arrays for both the entry boxes, and the corresponding booleans which determine if they are empty
        entries = [entry_Name, entry_Date, entry_Date2, entry_Photographer, entry_Desc]
        empty = [Name_empty, Date_empty, Date2_empty, Photographer_empty, Desc_empty]

        #This iterative function will perform a presence check for each entry
        for i in entries:  
            if entries.index(i) == 1 or entries.index == 2: #First the function will check for specific cases to also run type checking
                format_date = "%d/%m/%Y"
                try:      #This try block will validate whether the given dates are in the correct format
                    datetime.strptime(i.get(), format_date)
                    allow_destroy_format = True
                except ValueError:     
                    allow_destroy_format = False
            elif entries.index(i) == 4:   #This section makes sure that the photo description is not more than 250 characters
                description = i.get()
                if description.__len__() > 250:
                    allow_destroy_format = False

            if i.get() == "":
                next
            else:
                index = entries.index(i)
                empty[index] = False
                allow_destroy_presence = True
                next

        #Closes the window if the data is fine, otherwise outputs an error message
        if allow_destroy_presence == True and allow_destroy_format== True:
            formwindow.destroy()
            window.deiconify()
        elif allow_destroy_format == False and allow_destroy_presence == True:
            messagebox.showerror("Error", "Please ensure your dates are valid (dd/mm/yyyy), and your photo description is less than 250 characters.")
        else:
            messagebox.showerror("Error", "Please ensure you fill out every box!")

    #Making a submit button for the data
    btn_submit = tk.Button(formwindow, text="Submit", relief=tk.RAISED, bd=2, command=submit_function)
    btn_submit.place(x=310, y=200)

    #This function deletes existing processed images before loading the next one
    def check_image(image_frame):
        for widget in image_frame.winfo_children():
                if widget != original_photo_label:
                    widget.destroy()

    #Making the function for greyscaling an image
    def greyscale(image1):
        check_image(image_frame)
        image2_array = np.array(image1)
        greyscale_array = np.mean(image2_array, axis=2).astype(np.uint8)  #Averaging the pixels and outputting to 8-bit
        global gphoto2
        gphoto2 = Image.fromarray(greyscale_array)
        gphoto3 = gphoto2.resize((300, 400), Image.LANCZOS)
        gphoto4 = ImageTk.PhotoImage(gphoto3)

        #Placing the image on the screen
        global grey_photo_label
        grey_photo_label = tk.Label(image_frame, image=gphoto4, text='Greyscale Image', compound='top', height=600, width=300, name='greyl') 
        grey_photo_label.image = gphoto4
        grey_photo_label.pack(side="right", padx=(25), pady=(25,300))

    #Making the function for blurring an image
    def blur(image1):
        check_image(image_frame)
        #Big image - for saving as file
        bphoto_rgb = image1.convert('RGB')
        global bphoto2
        bphoto2 = bphoto_rgb.filter(ImageFilter.BLUR)  #Carrying out an image blur function

        #Small image - for image preview
        bphoto_small = image1.resize((300, 400), Image.LANCZOS)
        bphoto_small_rgb = bphoto_small.convert('RGB')
        bphoto_small2 = bphoto_small_rgb.filter(ImageFilter.BLUR)
        bphoto4 = ImageTk.PhotoImage(bphoto_small2)

        #Placing the image on the screen
        global blur_photo_label
        blur_photo_label = tk.Label(image_frame, image=bphoto4, text='Blurred Image', compound='top', height=600, width=300, name='blurl') 
        blur_photo_label.image = bphoto4
        blur_photo_label.pack(side="right", padx=(25), pady=(25,300))

    #Making the function for Salt-and-Pepper noise removal
    def invert(image1):
        check_image(image_frame)
        iphoto = image1.convert('RGB')
        global iphoto2
        iphoto2 = ImageOps.invert(iphoto)
        iphoto3 = iphoto2.resize((300, 400), Image.LANCZOS)
        iphoto4 = ImageTk.PhotoImage(iphoto3)

        #Placing the image on the screen
        global invert_photo_label
        invert_photo_label = tk.Label(image_frame, image=iphoto4, text='Inverted Image', compound='top', height=600, width=300, name='invertl') 
        invert_photo_label.image = iphoto4
        invert_photo_label.pack(side="right", padx=(25), pady=(25,300))

    #Making the function for the save button
    def save():
        for widget in image_frame.winfo_children():
            if widget.winfo_name() == 'invertl':
                file_path = filedialog.asksaveasfilename(defaultextension=".png", filetypes=[("PNG files", "*.png"), ("JPEG files", "*.jpg"), ("All files", "*.*")])
                if file_path:
                    # Save the image to the selected path
                    iphoto2.save(file_path)
            elif widget.winfo_name() == 'blurl':
                file_path = filedialog.asksaveasfilename(defaultextension=".png", filetypes=[("PNG files", "*.png"), ("JPEG files", "*.jpg"), ("All files", "*.*")])
                if file_path:
                    # Save the image to the selected path
                    bphoto2.save(file_path)
            elif widget.winfo_name() == 'greyl':
                file_path = filedialog.asksaveasfilename(defaultextension=".png", filetypes=[("PNG files", "*.png"), ("JPEG files", "*.jpg"), ("All files", "*.*")])
                if file_path:
                    # Save the image to the selected path
                    gphoto2.save(file_path)




    #Making the image processing buttons
    btn_greyscale = tk.Button(frm_buttons, text="Greyscale Image", command=lambda: greyscale(image1), bg='#44B2B8')
    btn_blur = tk.Button(frm_buttons, text="Image Blurring", bg='#CFCE8C', command=lambda: blur(image1))
    btn_invert = tk.Button(frm_buttons, text="Image Inversion", bg='#5A4CCF', command=lambda: invert(image1))

    #Making a button to save the processed image
    btn_save = tk.Button(frm_buttons, text="Save As...", command=save)

    #Placing the buttons
    btn_greyscale.grid(row=2, column=0, sticky="ew", padx=5, pady=(50,5))
    btn_blur.grid(row=3, column=0, sticky="ew", padx=5, pady=5)
    btn_invert.grid(row=4, column=0, sticky="ew", padx=5, pady=5)

    btn_save.grid(row=1, column=0, sticky="ew", padx=5, pady=5)
    


#Making the open and save buttons
btn_open = tk.Button(frm_buttons, text="Open File", command=browse_file)




#Placing buttons on main window
btn_open.grid(row=0, column=0, sticky="ew", padx=5, pady=5)




#Keeping the main window active
window.mainloop()
