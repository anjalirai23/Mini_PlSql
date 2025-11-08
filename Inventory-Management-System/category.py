from tkinter import *
from tkinter import ttk, messagebox
import mysql.connector
from mysql.connector import Error
import re

class categoryClass:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1150x550+300+200")
        self.root.title("Inventory Management System | Manage Category")
        self.root.config(bg="#f9fafb")
        self.root.resizable(False, False)
        self.root.focus_force()

        # ---------------- Variables ----------------
        self.var_cat_id = StringVar()
        self.var_name = StringVar()

        # ---------------- Title ----------------
        title = Label(self.root, text="Manage Product Categories",
                      font=("goudy old style", 26, "bold"),
                      bg="#184a45", fg="white", pady=8)
        title.pack(side=TOP, fill=X)

        # ---------------- Left Frame (Form) ----------------
        form_frame = Frame(self.root, bd=3, relief=RIDGE, bg="white")
        form_frame.place(x=30, y=80, width=480, height=420)

        lbl_name = Label(form_frame, text="Enter Category Name:",
                         font=("goudy old style", 18, "bold"), bg="white")
        lbl_name.place(x=30, y=40)

        self.txt_name = Entry(form_frame, textvariable=self.var_name,
                              font=("goudy old style", 18),
                              bg="#f7f7f7", relief=SOLID)
        self.txt_name.place(x=30, y=90, width=350, height=35)

        # Validation message label
        self.lbl_msg = Label(form_frame, text="", font=("goudy old style", 12),
                             fg="red", bg="white")
        self.lbl_msg.place(x=30, y=130)

        # Buttons
        Button(form_frame, text="Add", command=self.add,
               font=("goudy old style", 15, "bold"), bg="#4caf50",
               fg="white", cursor="hand2").place(x=30, y=180, width=120, height=35)

        Button(form_frame, text="Delete", command=self.delete,
               font=("goudy old style", 15, "bold"), bg="#dc2626",
               fg="white", cursor="hand2").place(x=170, y=180, width=120, height=35)

        Button(form_frame, text="Clear", command=self.clear,
               font=("goudy old style", 15, "bold"), bg="#0284c7",
               fg="white", cursor="hand2").place(x=310, y=180, width=120, height=35)

        # ---------------- Right Frame (Table) ----------------
        right_frame = Frame(self.root, bd=3, relief=RIDGE, bg="white")
        right_frame.place(x=530, y=80, width=580, height=420)

        lbl_list = Label(right_frame, text="Existing Categories",
                         font=("goudy old style", 18, "bold"), bg="#184a45", fg="white")
        lbl_list.pack(side=TOP, fill=X)

        # Scrollbars
        scrolly = Scrollbar(right_frame, orient=VERTICAL)
        scrollx = Scrollbar(right_frame, orient=HORIZONTAL)

        self.CategoryTable = ttk.Treeview(right_frame,
                                          columns=("cid", "name"),
                                          yscrollcommand=scrolly.set,
                                          xscrollcommand=scrollx.set)
        scrollx.pack(side=BOTTOM, fill=X)
        scrolly.pack(side=RIGHT, fill=Y)
        scrollx.config(command=self.CategoryTable.xview)
        scrolly.config(command=self.CategoryTable.yview)

        self.CategoryTable.heading("cid", text="Category ID")
        self.CategoryTable.heading("name", text="Category Name")
        self.CategoryTable["show"] = "headings"

        self.CategoryTable.column("cid", width=100)
        self.CategoryTable.column("name", width=250)

        self.CategoryTable.pack(fill=BOTH, expand=1)
        self.CategoryTable.bind("<ButtonRelease-1>", self.get_data)

        # Styling
        style = ttk.Style()
        style.configure("Treeview", rowheight=28, font=("goudy old style", 13))
        style.configure("Treeview.Heading", font=("goudy old style", 14, "bold"))
        style.map("Treeview", background=[("selected", "#93c5fd")])

        # Load Data
        self.show()

    # ---------------- Database Connection ----------------
    def connect_db(self):
        try:
            con = mysql.connector.connect(
                host="localhost",
                user="root",
                password="2323",
                database="ims"
            )
            return con
        except Error as e:
            messagebox.showerror("Database Error", f"MySQL Connection Failed!\n{str(e)}", parent=self.root)
            return None

    # ---------------- Validation ----------------
    def validate_name(self):
        name = self.var_name.get().strip()
        if name == "":
            self.lbl_msg.config(text="Category name is required.")
            return False
        if not re.match("^[A-Za-z ]+$", name):
            self.lbl_msg.config(text="Only letters and spaces are allowed.")
            return False
        self.lbl_msg.config(text="")
        return True

    # ---------------- Add Category ----------------
    def add(self):
        if not self.validate_name():
            return
        con = self.connect_db()
        if con is None:
            return
        cur = con.cursor()
        try:
            cur.execute("SELECT * FROM category WHERE name=%s", (self.var_name.get(),))
            row = cur.fetchone()
            if row:
                messagebox.showerror("Error", "❌ Category already exists!", parent=self.root)
            else:
                cur.execute("INSERT INTO category(name) VALUES(%s)", (self.var_name.get(),))
                con.commit()
                messagebox.showinfo("Success", "✅ Category Added Successfully", parent=self.root)
                self.clear()
        except Error as ex:
            messagebox.showerror("Error", f"Database Error: {str(ex)}", parent=self.root)
        finally:
            cur.close()
            con.close()

    # ---------------- Show All ----------------
    def show(self):
        con = self.connect_db()
        if con is None:
            return
        cur = con.cursor()
        try:
            cur.execute("SELECT * FROM category ORDER BY cid ASC")
            rows = cur.fetchall()
            self.CategoryTable.delete(*self.CategoryTable.get_children())
            for row in rows:
                self.CategoryTable.insert('', END, values=row)
        except Error as ex:
            messagebox.showerror("Error", f"Database Error: {str(ex)}", parent=self.root)
        finally:
            cur.close()
            con.close()

    # ---------------- Get Data ----------------
    def get_data(self, ev):
        f = self.CategoryTable.focus()
        content = (self.CategoryTable.item(f))
        row = content['values']
        if row:
            self.var_cat_id.set(row[0])
            self.var_name.set(row[1])
            self.lbl_msg.config(text="")

    # ---------------- Clear ----------------
    def clear(self):
        self.var_cat_id.set("")
        self.var_name.set("")
        self.txt_name.config(bg="#f7f7f7")
        self.lbl_msg.config(text="")
        self.show()

    # ---------------- Delete ----------------
    def delete(self):
        if self.var_cat_id.get() == "":
            messagebox.showerror("Error", "Select a category to delete.", parent=self.root)
            return
        con = self.connect_db()
        if con is None:
            return
        cur = con.cursor()
        try:
            cur.execute("SELECT * FROM category WHERE cid=%s", (self.var_cat_id.get(),))
            row = cur.fetchone()
            if row is None:
                messagebox.showerror("Error", "Invalid Category ID", parent=self.root)
            else:
                confirm = messagebox.askyesno("Confirm Deletion",
                                              f"Are you sure you want to delete '{self.var_name.get()}'?",
                                              parent=self.root)
                if confirm:
                    cur.execute("DELETE FROM category WHERE cid=%s", (self.var_cat_id.get(),))
                    con.commit()
                    messagebox.showinfo("Deleted", "🗑 Category deleted successfully.", parent=self.root)
                    self.clear()
        except Error as ex:
            messagebox.showerror("Error", f"Database Error: {str(ex)}", parent=self.root)
        finally:
            cur.close()
            con.close()


if __name__ == "__main__":
    root = Tk()
    obj = categoryClass(root)
    root.mainloop()
