                             #    Student Management System    #

from tkinter import *
from tkinter import messagebox
from PIL import Image, ImageTk 

# -------------------------------------------------------- Funnctionality part ---------------------------------------------------------------------

def Login():
    if usernameEntry.get() == '' or passwordEntry.get() == '':
        messagebox.showerror('Error','Fill the Information')
    elif usernameEntry.get() == 'Rohan' and passwordEntry.get() == '1234':
        messagebox.showinfo('Success','Welcome')
        window.destroy()
        import sms

    else:
        messagebox.showerror('Error','Invalid Username or Password')
        
# ----------------------------------------------------- GUI part --------------------------------------------------------------------
window = Tk()

window.geometry('1280x700+0+0')
window.title('Login System of Student')

window.resizable(False,False)

# You can use Immage.open for only jpg file
backg_image = Image.open('bg.jpg')  
backg_image = backg_image.resize((1280, 700))
backg_image = ImageTk.PhotoImage(backg_image)      

bglabel = Label(window,image = backg_image)
bglabel.place(x = 0, y = 0, relwidth = 1, relheight = 1)

loginFrame = Frame(window, bg = "#cfe3fb")     # bg means background color
loginFrame.place(x = 400, y = 150)

# -------------------------------------------- PhotoImage is used for png files -------------------------------------------------------------
logoImage = PhotoImage(file = 'logo.png')

logoLabel = Label(loginFrame, image = logoImage)
# --------------------------------------------- we can use grid() instead of place --------------------------------------------------------------
logoLabel.grid(row = 0, column = 0, columnspan = 2, pady = 15)       # pady mmeans vertical space

# ----------------------------------------------- for username and logo ----------------------------------------------------------
usernameImage = PhotoImage(file = 'user.png')
usernameLabel = Label(loginFrame, image = usernameImage, text = 'Username', compound = LEFT, font = ('times new roman', 20, 'bold'), padx = 10)   #padx meanx horizontal space
usernameLabel.grid(row = 1, column = 0)

usernameEntry = Entry(loginFrame,font = ( 'Courier New', 15, 'bold'), bd = 5, fg = "navy")     # fg means text color, and bd means border width
usernameEntry.grid(row = 1, column = 1, padx = 20)

# --------------------------------------------------- For Password---------------------------------------
usernamePass =  PhotoImage(file = 'key.png')
passwordLabel = Label(loginFrame, image = usernamePass, text = 'Password', compound = LEFT, font = ('times new  roman', 18, 'bold'), padx = 10)
passwordLabel.grid(row = 2, column = 0, pady = 20)

passwordEntry = Entry(loginFrame, font = ('Courier New', 15, 'bold'), bd = 5, fg = 'navy')
passwordEntry.grid(row = 2, column = 1, padx = 15)

loginButton = Button(loginFrame, text = 'Login', font = ('times new roman', 10, 'bold'), width = 10, fg = 'white', bg = 'cornflowerblue', cursor = 'hand2', command = Login)
loginButton.grid(row = 3, column = 1, pady = 10)
window.mainloop() 

 








