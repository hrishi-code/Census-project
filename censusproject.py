from tkinter import *
from tkinter import ttk
import sqlite3
from tkinter import messagebox

# Connect to the database
con = sqlite3.connect("census_db.db")
cur = con.cursor()

# Create the "census_data" table if it doesn't exist
cur.execute('''CREATE TABLE IF NOT EXISTS census_data (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT,
                age INTEGER,
                gender TEXT,
                city TEXT,
                occupation TEXT,
                contact TEXT,
                address TEXT
            )''')
con.commit()
con.close()

class Census:
    def __init__(self, root):
        self.root = root
        self.root.title("Census Data Management System")
        self.root.geometry("1350x700+0+0")

        title = Label(self.root, text="Census Data Management System", bd=10, relief=GROOVE,
                      font=("times new roman", 40, "bold"), bg="steel blue", fg="white")
        title.pack(side=TOP, fill=X)

        # Variables declaration
        self.ID_var = StringVar()
        self.name_var = StringVar()
        self.age_var = StringVar()
        self.gender_var = StringVar()
        self.city_var = StringVar()
        self.occupation_var = StringVar()
        self.contact_var = StringVar()

        self.search_by = StringVar()
        self.search_txt = StringVar()

        # Manage Frame
        Manage_Frame = Frame(self.root, bd=4, relief=RIDGE, bg="white")
        Manage_Frame.place(x=20, y=100, width=450, height=580)

        m_title = Label(Manage_Frame, text="Manage Census Data", bg="white", fg="black",
                        font=("times new roman", 20, "bold"))
        m_title.grid(row=0, columnspan=2, pady=20)

        lbl_id = Label(Manage_Frame, text="ID:", bg="white", fg="black",
                       font=("times new roman", 20, "bold"))
        lbl_id.grid(row=1, column=0, pady=10, padx=20, sticky="w")

        txt_ID = Entry(Manage_Frame, textvariable=self.ID_var, font=("times new roman", 15, "bold"), bd=5,
                       relief=GROOVE)
        txt_ID.grid(row=1, column=1, pady=10, padx=10, sticky="w")

        lbl_name = Label(Manage_Frame, text="Name:", bg="white", fg="black",
                         font=("times new roman", 20, "bold"))
        lbl_name.grid(row=2, column=0, pady=10, padx=20, sticky="w")

        txt_name = Entry(Manage_Frame, textvariable=self.name_var, font=("times new roman", 15, "bold"), bd=5,
                         relief=GROOVE)
        txt_name.grid(row=2, column=1, pady=10, padx=10, sticky="w")

        lbl_age = Label(Manage_Frame, text="Age:", bg="white", fg="black",
                        font=("times new roman", 20, "bold"))
        lbl_age.grid(row=3, column=0, pady=10, padx=20, sticky="w")

        txt_age = Entry(Manage_Frame, textvariable=self.age_var, font=("times new roman", 15, "bold"), bd=5,
                        relief=GROOVE)
        txt_age.grid(row=3, column=1, pady=10, padx=10, sticky="w")

        lbl_gender = Label(Manage_Frame, text="Gender:", bg="white", fg="black",
                           font=("times new roman", 20, "bold"))
        lbl_gender.grid(row=4, column=0, pady=10, padx=20, sticky="w")

        combo_gender = ttk.Combobox(Manage_Frame, textvariable=self.gender_var, font=("times new roman", 15, "bold"),
                                    state="readonly")
        combo_gender['values'] = ("Male", "Female", "Other")
        combo_gender.grid(row=4, column=1, pady=10, padx=10, sticky="w")

        lbl_city = Label(Manage_Frame, text="City:", bg="white", fg="black",
                         font=("times new roman", 20, "bold"))
        lbl_city.grid(row=5, column=0, pady=10, padx=20, sticky="w")

        txt_city = Entry(Manage_Frame, textvariable=self.city_var, font=("times new roman", 15, "bold"), bd=5,
                         relief=GROOVE)
        txt_city.grid(row=5, column=1, pady=10, padx=10, sticky="w")

        lbl_occupation = Label(Manage_Frame, text="Occupation:", bg="white", fg="black",
                               font=("times new roman", 20, "bold"))
        lbl_occupation.grid(row=6, column=0, pady=10, padx=20, sticky="w")

        txt_occupation = Entry(Manage_Frame, textvariable=self.occupation_var, font=("times new roman", 15, "bold"), bd=5,
                               relief=GROOVE)
        txt_occupation.grid(row=6, column=1, pady=10, padx=10, sticky="w")

        lbl_contact = Label(Manage_Frame, text="Contact:", bg="white", fg="black",
                            font=("times new roman", 20, "bold"))
        lbl_contact.grid(row=7, column=0, pady=10, padx=20, sticky="w")

        txt_contact = Entry(Manage_Frame, textvariable=self.contact_var, font=("times new roman", 15, "bold"), bd=5,
                            relief=GROOVE)
        txt_contact.grid(row=7, column=1, pady=10, padx=10, sticky="w")

        lbl_address = Label(Manage_Frame, text="Address:", bg="white", fg="black",
                            font=("times new roman", 20, "bold"))
        lbl_address.grid(row=8, column=0, pady=10, padx=20, sticky="w")

        self.txt_address = Text(Manage_Frame, width=25, height=4)
        self.txt_address.grid(row=8, column=1, pady=10, padx=10, sticky="w")

        # Button Frame
        Button_Frame = Frame(Manage_Frame, bd=4, relief=RIDGE, bg="white")
        Button_Frame.place(x=20, y=500, width=400)

        Add_Btn = Button(Button_Frame, text="Add", width=10, command=self.add_record)
        Add_Btn.grid(row=0, column=0, padx=10, pady=10)

        Update_Btn = Button(Button_Frame, text="Update", width=10, command=self.update_record)
        Update_Btn.grid(row=0, column=1, padx=10, pady=10)

        Delete_Btn = Button(Button_Frame, text="Delete", width=10, command=self.delete_record)
        Delete_Btn.grid(row=0, column=2, padx=10, pady=10)

        Clear_Btn = Button(Button_Frame, text="Clear", width=10, command=self.clear)
        Clear_Btn.grid(row=0, column=3, padx=10, pady=10)

        # Detail Frame
        Detail_Frame = Frame(self.root, bd=4, relief=RIDGE, bg="white")
        Detail_Frame.place(x=500, y=100, width=800, height=580)

        lbl_search = Label(Detail_Frame, text="Search by:", bg="white", fg="black",
                           font=("times new roman", 20, "bold"))
        lbl_search.grid(row=0, column=0, pady=10, padx=20, sticky="w")

        combo_search = ttk.Combobox(Detail_Frame, textvariable=self.search_by, width=10,
                                    font=("times new roman", 15, "bold"), state="readonly")
        combo_search['values'] = ("name", "age", "gender", "city", "occupation")
        combo_search.grid(row=0, column=1, pady=10, padx=10, sticky="w")

        txt_search = Entry(Detail_Frame, textvariable=self.search_txt, font=("times new roman", 14, "bold"), bd=5,
                           relief=GROOVE)
        txt_search.grid(row=0, column=2, pady=10, padx=10, sticky="w")

        Search_Btn = Button(Detail_Frame, text="Search", width=10, command=self.search_record)
        Search_Btn.grid(row=0, column=3, padx=10, pady=10)
        Showall_Btn = Button(Detail_Frame, text="Show All", width=10, command=self.fetch_data)
        Showall_Btn.grid(row=0, column=4, padx=10, pady=10)

        # Table Frame
        Table_Frame = Frame(Detail_Frame, bd=4, relief=RIDGE, bg="white")
        Table_Frame.place(x=10, y=70, width=760, height=500)

        scroll_x = Scrollbar(Table_Frame, orient=HORIZONTAL)
        scroll_y = Scrollbar(Table_Frame, orient=VERTICAL)
        
        self.Census_table = ttk.Treeview(Table_Frame, columns=("id", "name", "age", "gender", "city", "occupation", "contact", "address"), xscrollcommand=scroll_x.set, yscrollcommand=scroll_y.set)
        
        scroll_x.pack(side=BOTTOM, fill=X)
        scroll_y.pack(side=RIGHT, fill=Y)
        scroll_x.config(command=self.Census_table.xview)
        scroll_y.config(command=self.Census_table.yview)

        self.Census_table.heading("id", text="ID")
        self.Census_table.heading("name", text="Name")
        self.Census_table.heading("age", text="Age")
        self.Census_table.heading("gender", text="Gender")
        self.Census_table.heading("city", text="City")
        self.Census_table.heading("occupation", text="Occupation")
        self.Census_table.heading("contact", text="Contact")
        self.Census_table.heading("address", text="Address")

        self.Census_table['show'] = 'headings'

        self.Census_table.column("id", width=50)
        self.Census_table.column("name", width=150)
        self.Census_table.column("age", width=70)
        self.Census_table.column("gender", width=100)
        self.Census_table.column("city", width=100)
        self.Census_table.column("occupation", width=150)
        self.Census_table.column("contact", width=100)
        self.Census_table.column("address", width=200)

        self.Census_table.pack(fill=BOTH, expand=1)
        self.Census_table.bind("<ButtonRelease-1>", self.get_cursor)

        self.fetch_data()

    def add_record(self):
        if self.name_var.get() == "" or self.age_var.get() == "":
            messagebox.showerror("Error", "All fields are required!")
        else:
            con = sqlite3.connect("census_db.db")
            cur = con.cursor()
            cur.execute("INSERT INTO census_data (name, age, gender, city, occupation, contact, address) VALUES (?, ?, ?, ?, ?, ?, ?)",
                        (self.name_var.get(), self.age_var.get(), self.gender_var.get(), self.city_var.get(),
                         self.occupation_var.get(), self.contact_var.get(), self.txt_address.get('1.0', END)))
            con.commit()
            self.fetch_data()
            self.clear()
            con.close()
            messagebox.showinfo("Success", "Record has been added")

    def fetch_data(self):
        con = sqlite3.connect("census_db.db")
        cur = con.cursor()
        cur.execute("SELECT * FROM census_data")
        rows = cur.fetchall()
        if rows != 0:
            self.Census_table.delete(*self.Census_table.get_children())
            for row in rows:
                self.Census_table.insert('', END, values=row)
            con.commit()
        con.close()

    def clear(self):
        self.ID_var.set("")
        self.name_var.set("")
        self.age_var.set("")
        self.gender_var.set("")
        self.city_var.set("")
        self.occupation_var.set("")
        self.contact_var.set("")
        self.txt_address.delete("1.0", END)

    def get_cursor(self, ev):
        cursor_row = self.Census_table.focus()
        contents = self.Census_table.item(cursor_row)
        row = contents['values']
        self.ID_var.set(row[0])
        self.name_var.set(row[1])
        self.age_var.set(row[2])
        self.gender_var.set(row[3])
        self.city_var.set(row[4])
        self.occupation_var.set(row[5])
        self.contact_var.set(row[6])
        self.txt_address.delete("1.0", END)
        self.txt_address.insert(END, row[7])

    def update_record(self):
        if self.ID_var.get() == "":
            messagebox.showerror("Error", "Please select a record to update")
        else:
            con = sqlite3.connect("census_db.db")
            cur = con.cursor()
            cur.execute("UPDATE census_data SET name=?, age=?, gender=?, city=?, occupation=?, contact=?, address=? WHERE id=?", (
                self.name_var.get(), self.age_var.get(), self.gender_var.get(), self.city_var.get(),
                self.occupation_var.get(), self.contact_var.get(), self.txt_address.get('1.0', END), self.ID_var.get()))
            con.commit()
            self.fetch_data()
            self.clear()
            con.close()
            messagebox.showinfo("Success", "Record has been updated")

    def delete_record(self):
        if self.ID_var.get() == "":
            messagebox.showerror("Error", "Please select a record to delete")
        else:
            con = sqlite3.connect("census_db.db")
            cur = con.cursor()
            cur.execute("DELETE FROM census_data WHERE id=?", (self.ID_var.get(),))
            con.commit()
            con.close()
            self.fetch_data()
            self.clear()
            messagebox.showinfo("Success", "Record has been deleted")

    def search_record(self):
        con = sqlite3.connect("census_db.db")
        cur = con.cursor()
        cur.execute("SELECT * FROM census_data WHERE " + str(self.search_by.get()) + " LIKE ?", ('%' + str(self.search_txt.get()) + '%',))
        rows = cur.fetchall()
        if rows != 0:
            self.Census_table.delete(*self.Census_table.get_children())
            for row in rows:
                self.Census_table.insert('', END, values=row)
            con.commit()
        con.close()

root = Tk()
obj = Census(root)
root.mainloop()
