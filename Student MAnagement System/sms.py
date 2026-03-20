from tkinter import *
import time
import ttkthemes
from tkinter import ttk, messagebox,filedialog      # ttk is additional module it is used to apply themme
import pymysql
import pandas
from pywin.scintilla.formatter import STYLE_IDENTIFIER

# --------------------------------------------------- Functionality Part -----------------------------------------------------

# -----------------------------------------------------------------------------------------------------------------------------
# --------------------------------------------------- For EXIT BUTTON --------------------------------------------------------

def iexit():
    result = messagebox.askyesno('Confirm','Do you want to exit?')
    if result:
        root.destroy()
    else:
        pass

# -----------------------------------------------------------------------------------------------------------------------------
# --------------------------------------------------- For EXPORT BUTTON -----------------------------------------------------
def export_data():
    url = filedialog.asksaveasfilename(defaultextension = '.csv', filetypes = [('CSV files', '*.csv'), ('Excel files', '*.xlsx'), ('Text files', '*.txt')])
    indexing = studentTable.get_children()
    newlist = []
    for index in indexing:
        content = studentTable.item(index)
        datalist = content['values']
        newlist.append(datalist)

    table = pandas.DataFrame(newlist, columns = ['Id', 'Name', 'Mobile', 'Email', 'Address', 'Gender', 'DOB', 'Added Date', 'Added Time'])
    if url.endswith('.csv'):
        table.to_csv(url, index = False)
    elif url.endswith('.xlsx'):
        table.to_excel(url, index = False)
    elif url.endswith('.txt'):
        table.to_csv(url, index = False, sep = '\t')

# ---------------------------------------------------------------------------------------------------------------------------
# --------------------------------------------------- Comman Toplevel data -------------------------------------------------

def toplevel_data(title, button_text, command):
    global idEntry, phoneEntry, nameEntry, emailEntry, addressEntry, genderEntry, dobEntry, screen
    screen = Toplevel()
    screen.title(title)
    screen.grab_set()  # this grab_set() method not allows you to click anywhere
    screen.resizable(False, False)
    idLabel = Label(screen, text = 'ID', font = ('times new roman', 20, 'bold'))
    idLabel.grid(row = 0, column = 0, padx = 30, pady = 15, sticky = W)
    idEntry = Entry(screen, font = ('Helvetica', 15, 'bold'), width = 24)
    idEntry.grid(row = 0, column = 1, pady = 15, padx = 10)

    nameLabel = Label(screen, text = 'Name', font = ('times new roman', 20, 'bold'))
    nameLabel.grid(row = 1, column = 0, padx = 30, pady = 15, sticky = W)
    nameEntry = Entry(screen, font = ('Helvetica', 15, 'bold'), width = 24)
    nameEntry.grid(row = 1, column = 1, pady = 15, padx = 10)

    phoneLabel = Label(screen, text = 'Phone', font = ('times new roman', 20, 'bold'))
    phoneLabel.grid(row = 2, column = 0, padx = 30, pady = 15, sticky = W)
    phoneEntry = Entry(screen, font = ('Helvetica', 15, 'bold'), width = 24)
    phoneEntry.grid(row = 2, column = 1, pady = 15, padx = 10)

    emailLabel = Label(screen, text = 'Email', font = ('times new roman', 20, 'bold'))
    emailLabel.grid(row = 3, column = 0, padx = 30, pady = 15, sticky = W)
    emailEntry = Entry(screen, font = ('Helvetica', 15, 'bold'), width = 24)
    emailEntry.grid(row = 3, column = 1, pady = 15, padx = 10)

    addressLabel = Label(screen, text = 'Address', font = ('times new roman', 20, 'bold'))
    addressLabel.grid(row = 4, column = 0, padx = 30, pady = 15, sticky = W)
    addressEntry = Entry(screen, font = ('Helvetica', 15, 'bold'), width = 24)
    addressEntry.grid(row = 4, column = 1, pady = 15, padx = 10)

    genderLabel = Label(screen, text = 'Gender', font = ('times new roman', 20, 'bold'))
    genderLabel.grid(row = 5, column = 0, padx = 30, pady = 15, sticky = W)
    genderEntry = Entry(screen, font = ('Helvetica', 15, 'bold'), width = 24)
    genderEntry.grid(row=5, column=1, pady=15, padx=10)

    dobLabel = Label(screen, text = 'D.O.B', font = ('times new roman', 20, 'bold'))
    dobLabel.grid(row = 6, column = 0, padx = 30, pady = 15, sticky = W)
    dobEntry = Entry(screen, font = ('Helvetica', 15, 'bold'), width = 24)
    dobEntry.grid(row = 6, column = 1, pady = 15, padx = 10)

    student_button = ttk.Button(screen, text = button_text, command = command)
    student_button.grid(row = 7, columnspan = 4, pady = 15)

    if title == 'Update Student':
        indexing = studentTable.focus()

        content = studentTable.item(indexing)
        listdata = content['values']
        idEntry.insert(0, listdata[0])
        nameEntry.insert(0, listdata[1])
        phoneEntry.insert(0, listdata[2])
        emailEntry.insert(0, listdata[3])
        addressEntry.insert(0, listdata[4])
        genderEntry.insert(0, listdata[5])
        dobEntry.insert(0, listdata[6])

# -----------------------------------------------------------------------------------------------------------------------
# ------------------------------------------ For UPDATE STUDENT INFORMATION ---------------------------------------------

def update_data():
    query = 'update std_info set name = %s, mobile = %s, email = %s, address = %s, gender = %s, dob = %s, date = %s, time = %s where id = %s'
    mycursor.execute(query,(nameEntry.get(), phoneEntry.get(), emailEntry.get(), addressEntry.get(),
                            genderEntry.get(), dobEntry.get(), date, cur_time, idEntry.get()))
    con.commit()
    messagebox.showinfo('Success', f'Id {idEntry.get()} is modify Successfully', parent = screen)
    screen.destroy()
    show_student()

# ----------------------------------------------------------------------------------------------------------------------
# --------------------------------------------------- For SHOW BUTTON --------------------------------------------------

def show_student():
    query = 'select * from std_info'
    mycursor.execute(query)
    fetched_data = mycursor.fetchall()
    studentTable.delete(*studentTable.get_children())
    for data in fetched_data:
        studentTable.insert('', END, values=data)

# ----------------------------------------------------------------------------------------------------------------------
# -------------------------------------------------- For DELETE BUTTON -------------------------------------------------

def delete_student():
    indexing = studentTable.focus()
    print(indexing)
    content = studentTable.item(indexing)
    content_id = content['values'][0]
    query = 'delete from std_info where id = %s'
    mycursor.execute(query, content_id)
    con.commit()
    messagebox.showinfo('Delete', f'Id {content_id} is deleted succesfully')
    query = 'select * from std_info'
    mycursor.execute(query)
    fetched_data = mycursor.fetchall()
    studentTable.delete(*studentTable.get_children())
    for data in fetched_data:
        studentTable.insert('', END, values = data)

# ----------------------------------------------------------------------------------------------------------------------
# ------------------------------------------------------- For SEARCH BUTTON --------------------------------------------

def search_data():
    query = 'select * from std_info where id = %s or name = %s or email = %s or mobile = %s or address = %s or gender = %s or dob = %s'
    mycursor.execute(query, (idEntry.get(), nameEntry.get(), emailEntry.get(), phoneEntry.get(), addressEntry.get(), genderEntry.get(), dobEntry.get()))
    studentTable.delete(*studentTable.get_children())
    screen.destroy()
    fetched_data = mycursor.fetchall()
    for data in fetched_data:
        studentTable.insert('', END, values = data)

# ----------------------------------------------------------------------------------------------------------------------
# ------------------------------------------------- For ADD BUTTON -----------------------------------------------------

def add_data():
    if idEntry.get() == '' or nameEntry.get() == '' or phoneEntry.get() == '' or emailEntry.get() == '' or addressEntry.get() == '' or genderEntry.get() == '' or dobEntry.get() == '' :
        messagebox.showerror('Error', 'All Feilds are required', parent = screen)

    else:
        try:
            query = 'insert into std_info values(%s, %s, %s, %s, %s, %s, %s, %s, %s)'
            mycursor.execute(query, (idEntry.get(), nameEntry.get(), phoneEntry.get(), emailEntry.get(), addressEntry.get(), genderEntry.get(), dobEntry.get(),date, cur_time))

            con.commit()
            result = messagebox.askyesno('Confirm','Data added succesfully. Do you want to clean the form?', parent = screen)
            if result:
                idEntry.delete(0, END)
                nameEntry.delete(0, END)
                phoneEntry.delete(0, END)
                emailEntry.delete(0, END)
                addressEntry.delete(0, END)
                genderEntry.delete(0, END)
                dobEntry.delete(0, END)
            else:
                pass

        except:
            messagebox.showerror('Error', 'Id cannot be repeated', parent = screen)
            screen.destroy()
            return

        query = 'select * from std_info'
        mycursor.execute(query)
        fetched_data = mycursor.fetchall()
        studentTable.delete(*studentTable.get_children())
        for data in fetched_data:
            studentTable.insert('', END, values = data)

# ----------------------------------------------------------------------------------------------------------------------
# ------------------------------------------ For connection of databases -----------------------------------------------

def connect_database():
    def connect():
        global mycursor, con
        try:
            con = pymysql.connect(host = hostEntry.get(), user = usernameEntry.get(), password = passwordEntry.get())
            mycursor = con.cursor()
            # messagebox.showinfo('Success', 'Database Connection is Successful',parent = connectWindow)
        except:
            messagebox.showerror('Error', 'Invalid Details',parent = connectWindow)
        try:
            query = 'create database studentinfo'
            mycursor.execute(query)
            query = 'use studentinfo'
            mycursor.execute(query)
            query = '''create table std_info(
            id int not null primary key,
            name varchar(100),
            mobile varchar(10),
            email varchar(100),
            address varchar(100),
            gender varchar(100),
            dob varchar(100),
            date varchar(100),
            time varchar(100)
            )'''
            mycursor.execute(query)

        except:
            query = 'use studentinfo'
            mycursor.execute(query)
        messagebox.showinfo('Success', 'Database Connection is Successful', parent = connectWindow)
        connectWindow.destroy()
        add_button.config(state = NORMAL)
        search_button.config(state = NORMAL)
        update_button.config(state = NORMAL)
        show_button.config(state = NORMAL)
        export_button.config(state = NORMAL)
        delete_button.config(state = NORMAL)


    connectWindow = Toplevel()
    connectWindow.grab_set()
    connectWindow.geometry('470x250+550+230')
    connectWindow.title('Database Connection')
    connectWindow.resizable(0,0)

    hostnameLabel = ttk.Label(connectWindow,text = 'Host name', font = ('arial', 15, 'bold'))
    hostnameLabel.grid(row = 0, column = 0, padx = 20)

    hostEntry = Entry(connectWindow, font = ('Helvetica', 15, 'bold'), bd = 2)
    hostEntry.grid(row = 0, column = 1, padx = 40,pady = 20)

    usernameLabel = ttk.Label(connectWindow, text = 'User Name', font = ('arial', 15, 'bold'))
    usernameLabel.grid(row = 1, column = 0, padx = 20)

    usernameEntry = Entry(connectWindow, font = ('Helvetica', 15, 'bold'), bd = 2)
    usernameEntry.grid(row = 1, column = 1, padx = 40, pady = 20)

    passwordLabel = ttk.Label(connectWindow,text = 'Password', font = ('arial', 15, 'bold'))
    passwordLabel.grid(row = 2, column = 0, padx = 20)

    passwordEntry = Entry(connectWindow, font = ('Helvetica', 15, 'bold'), bd = 2)
    passwordEntry.grid(row = 2, column = 1, padx = 40, pady = 20)

    connectButton = ttk.Button(connectWindow,text = 'CONNECT',command = connect)
    connectButton.grid(row = 3, columnspan = 2)

count = 0
text = ''

# ----------------------------------------------------------------------------------------------------------------------
# ------------------------------------------------------- For SLIDER ---------------------------------------------------

def slider():
    global text, count
    if count == len(s):
        count = 0
        text = ''
    text = text + s[count]
    sliderLabel.config(text = text)
    count += 1
    sliderLabel.after(120, slider)

# ----------------------------------------------------------------------------------------------------------------------
# --------------------------------------------------- For CLOCK --------------------------------------------------------

def clock():
    global date, cur_time
    date = time.strftime('%d/%m/%Y')
    cur_time = time.strftime('%H:%M:%S')
    datetimeLabel.config(text = f'  Date: {date}\nTime:{cur_time}')
    datetimeLabel.after(1000, clock)

# -------------------------------------------------------------------------------------------------------------------------
# ------------------------------------------- GUI Part --------------------------------------------------------------------
root = ttkthemes.ThemedTk()

root.get_themes()

root.set_theme('winxpblue')

root.geometry('1280x700+0+0')
root.title('Student Management System')

datetimeLabel = Label(root, font = ('times new roman', 18, 'bold'))
datetimeLabel.place(x = 5, y = 5)
clock()

s = 'Student Management System'
sliderLabel = Label(root, text = s, font = ('arial', 28, 'italic bold'), width = 25, padx = 150)
sliderLabel.place(x = 200, y = 0)
slider()

# Create Connect Button To Connect Database
connectButton = ttk.Button(root, text = 'Connect to Database',command = connect_database)   # for connection to database we call connect function
connectButton.place(x = 1100, y = 20, anchor = 'center')

# ---------------------------------------------- For Left Frame -------------------------------------------------
leftFrame = Frame(root)
leftFrame.place(x = 50, y = 80, width = 500, height = 550)

logo_image = PhotoImage(file = 'students.png')
logo_label = Label(leftFrame, image = logo_image)          # Label is widget that can display text or images
logo_label.grid(row = 0, column = 0, pady = 15)


add_button = ttk.Button(leftFrame, text = 'Add Student',width=18, state = DISABLED, command = lambda :toplevel_data('Add Student', 'Add Student', add_data))
add_button.grid(row = 1, column = 0, pady = 20)

search_button = ttk.Button(leftFrame, text = 'Search Student',width = 18, state = DISABLED, command = lambda:toplevel_data('Search Student', 'Search', search_data))
search_button.grid(row = 2, columnspan = 5,pady = 20)

delete_button = ttk.Button(leftFrame, text = 'Delete Student',width = 18, state = DISABLED, command = delete_student)
delete_button.grid(row = 3, column = 0, pady = 20)

update_button = ttk.Button(leftFrame, text = 'Update Student',width = 18, state = DISABLED, command = lambda :toplevel_data('Update Student', 'Update', update_data))
update_button.grid(row = 4, column = 0, pady = 20)

show_button = ttk.Button(leftFrame, text = 'Show Student',width = 18, state = DISABLED, command = show_student)
show_button.grid(row = 5, column = 0, pady = 20)

export_button = ttk.Button(leftFrame, text = 'Export Data',width=18, state = DISABLED, command = export_data)
export_button.grid(row = 6, column = 0, pady = 20)

exit_button = ttk.Button(leftFrame, text = 'Exit',width=18, command = iexit)
exit_button.grid(row = 7, column = 0, pady = 20)

# ------------------------------------------ For Right Frame --------------------------------------------------

rightFrame = Frame(root)
rightFrame.place(x = 400, y = 80, width = 820, height = 550)

# For ADD Scrollbar

scrollBarX = Scrollbar(rightFrame, orient = HORIZONTAL)
scrollBarY = Scrollbar(rightFrame, orient = VERTICAL)

# ----------------------------------- we have to add Treeview for tables -------------------------------------
studentTable = ttk.Treeview(rightFrame,columns = ('ID', 'Name', 'Mobile No', 'Email', 'Address', 'Gender', 'D.O.B', 'Added Date'
                                                , 'Added Time'), xscrollcommand=scrollBarX.set, yscrollcommand=scrollBarY.set)

scrollBarX.config(command = studentTable.xview)
scrollBarY.config(command = studentTable.yview)

scrollBarX.pack(side = BOTTOM,fill = X)
scrollBarY.pack(side = RIGHT,fill = Y)

studentTable.pack(fill = BOTH,expand = 1)

studentTable.heading('ID', text = 'ID')
studentTable.heading('Name', text = 'Name')
studentTable.heading('Mobile No', text = 'Mobile No')
studentTable.heading('Email', text = 'Email')
studentTable.heading('Address', text = 'Address')
studentTable.heading('Gender', text = 'Gender')
studentTable.heading('D.O.B', text = 'D.O.B')
studentTable.heading('Added Date', text = 'Added Date')
studentTable.heading('Added Time', text = 'Added Time')

studentTable.column('ID', width = 80, anchor = CENTER)
studentTable.column('Name', width = 250, anchor = CENTER)
studentTable.column('Mobile No', width = 200, anchor = CENTER)
studentTable.column('Email', width = 300, anchor = CENTER)
studentTable.column('Address', width = 500, anchor = CENTER)
studentTable.column('Gender', width = 170, anchor = CENTER)
studentTable.column('D.O.B', width = 200, anchor = CENTER)
studentTable.column('Added Date', width = 200, anchor = CENTER)
studentTable.column('Added Time', width = 200, anchor = CENTER)

style = ttk.Style()

style.configure('Treeview', rowheight = 40, font = ('Helvetica', 14, 'bold'))
style.configure('Treeview.heading', font = ('times new roman', 16, 'bold'), foreground = 'black')

studentTable.config(show = 'headings')


root.mainloop()

































