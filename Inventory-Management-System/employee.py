from tkinter import *
from tkinter import ttk, messagebox
import mysql.connector
import re
from datetime import datetime

class employeeClass:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1100x500+320+220")
        self.root.title("Inventory Management System - Employee Management")
        self.root.config(bg="#e8f0fe")  # Soft light-blue background
        self.root.resizable(False, False)
        self.root.focus_force()

        # ------------ Variables --------------
        self.var_searchby = StringVar()
        self.var_searchtxt = StringVar()
        self.var_emp_id = StringVar()
        self.var_gender = StringVar()
        self.var_contact = StringVar()
        self.var_name = StringVar()
        self.var_dob = StringVar()
        self.var_doj = StringVar()
        self.var_email = StringVar()
        self.var_utype = StringVar()
        self.var_salary = StringVar()

        # ---------- Colors -------------
        primary = "#0d47a1"   # Deep blue
        secondary = "#1976d2" # Medium blue
        accent = "#64b5f6"    # Light blue
        bg_light = "#f8fbff"  # Lightest background
        btn_green = "#43a047"
        btn_red = "#e53935"
        btn_gray = "#757575"

        # ---------- Search Frame -------------
        SearchFrame = LabelFrame(self.root, text="🔍 Search Employee", font=("Goudy Old Style", 13, "bold"),
                                 bd=2, relief=RIDGE, bg=bg_light, fg=primary)
        SearchFrame.place(x=250, y=20, width=600, height=70)

        cmb_search = ttk.Combobox(SearchFrame, textvariable=self.var_searchby,
                                  values=("Select", "email", "name", "contact"),
                                  state='readonly', justify=CENTER,
                                  font=("Goudy Old Style", 13))
        cmb_search.place(x=10, y=10, width=180)
        cmb_search.current(0)

        txt_search = Entry(SearchFrame, textvariable=self.var_searchtxt,
                           font=("Goudy Old Style", 13), bg="white", fg="#333").place(x=200, y=10, height=30)
        Button(SearchFrame, command=self.search, text="Search",
               font=("Goudy Old Style", 13, "bold"), bg=secondary, fg="white",
               cursor="hand2", activebackground=primary, activeforeground="white").place(x=420, y=9, width=150, height=30)

        # -------------- Title ---------------
        title = Label(self.root, text="EMPLOYEE MANAGEMENT PANEL", font=("Goudy Old Style", 18, "bold"),
                      bg=primary, fg="white", relief=RIDGE)
        title.place(x=0, y=100, relwidth=1, height=35)

        # -------------- Form Labels & Fields ---------------
        form_bg = Frame(self.root, bg=bg_light, bd=2, relief=RIDGE)
        form_bg.place(x=20, y=145, width=1060, height=130)

        Label(form_bg, text="Emp ID:", font=("Goudy Old Style", 13, "bold"), bg=bg_light).place(x=30, y=10)
        Entry(form_bg, textvariable=self.var_emp_id, font=("Goudy Old Style", 12),
              bg="white").place(x=120, y=10, width=180)

        Label(form_bg, text="Name:", font=("Goudy Old Style", 13, "bold"), bg=bg_light).place(x=340, y=10)
        Entry(form_bg, textvariable=self.var_name, font=("Goudy Old Style", 12),
              bg="white").place(x=420, y=10, width=180)

        Label(form_bg, text="Email:", font=("Goudy Old Style", 13, "bold"), bg=bg_light).place(x=640, y=10)
        Entry(form_bg, textvariable=self.var_email, font=("Goudy Old Style", 12),
              bg="white").place(x=710, y=10, width=200)

        Label(form_bg, text="Gender:", font=("Goudy Old Style", 13, "bold"), bg=bg_light).place(x=30, y=50)
        cmb_gender = ttk.Combobox(form_bg, textvariable=self.var_gender,
                                  values=("Select", "Male", "Female", "Other"),
                                  state='readonly', justify=CENTER, font=("Goudy Old Style", 12))
        cmb_gender.place(x=120, y=50, width=180)
        cmb_gender.current(0)

        Label(form_bg, text="Contact:", font=("Goudy Old Style", 13, "bold"), bg=bg_light).place(x=340, y=50)
        Entry(form_bg, textvariable=self.var_contact, font=("Goudy Old Style", 12),
              bg="white").place(x=420, y=50, width=180)

        Label(form_bg, text="User Type:", font=("Goudy Old Style", 13, "bold"), bg=bg_light).place(x=640, y=50)
        cmb_utype = ttk.Combobox(form_bg, textvariable=self.var_utype,
                                 values=("Select", "Admin", "Employee"), state='readonly',
                                 justify=CENTER, font=("Goudy Old Style", 12))
        cmb_utype.place(x=740, y=50, width=170)
        cmb_utype.current(0)

        Label(form_bg, text="DOB:", font=("Goudy Old Style", 13, "bold"), bg=bg_light).place(x=30, y=90)
        Entry(form_bg, textvariable=self.var_dob, font=("Goudy Old Style", 12),
              bg="white").place(x=120, y=90, width=180)
        Label(form_bg, text=" ", font=("Goudy Old Style", 10), bg=bg_light, fg="#888").place(x=305, y=92)

        Label(form_bg, text="DOJ:", font=("Goudy Old Style", 13, "bold"), bg=bg_light).place(x=340, y=90)
        Entry(form_bg, textvariable=self.var_doj, font=("Goudy Old Style", 12),
              bg="white").place(x=420, y=90, width=180)
        Label(form_bg, text=" ", font=("Goudy Old Style", 10), bg=bg_light, fg="#888").place(x=665, y=92)

        Label(form_bg, text="Salary:", font=("Goudy Old Style", 13, "bold"), bg=bg_light).place(x=640, y=90)
        Entry(form_bg, textvariable=self.var_salary, font=("Goudy Old Style", 12),
              bg="white").place(x=720, y=90, width=180)

        # ---------------- Buttons -----------------
        btn_frame = Frame(self.root, bg="#f4f7fa")
        btn_frame.place(x=330, y=290, width=440, height=40)

        Button(btn_frame, text="Save", command=self.add, font=("Goudy Old Style", 13, "bold"),
               bg=secondary, fg="white", cursor="hand2", activebackground=primary).place(x=0, y=5, width=100)
        Button(btn_frame, text="Update", command=self.update, font=("Goudy Old Style", 13, "bold"),
               bg=btn_green, fg="white", cursor="hand2", activebackground="#2e7d32").place(x=110, y=5, width=100)
        Button(btn_frame, text="Delete", command=self.delete, font=("Goudy Old Style", 13, "bold"),
               bg=btn_red, fg="white", cursor="hand2", activebackground="#b71c1c").place(x=220, y=5, width=100)
        Button(btn_frame, text="Clear", command=self.clear, font=("Goudy Old Style", 13, "bold"),
               bg=btn_gray, fg="white", cursor="hand2", activebackground="#424242").place(x=330, y=5, width=100)

        # ---------------- Table Frame -----------------
        emp_frame = Frame(self.root, bd=3, relief=RIDGE, bg="white")
        emp_frame.place(x=0, y=340, relwidth=1, height=160)

        style = ttk.Style()
        style.configure("Treeview.Heading", font=("Goudy Old Style", 12, "bold"), background=primary, foreground="white")
        style.configure("Treeview", font=("Goudy Old Style", 11), rowheight=25, background="white", fieldbackground="white")

        scrolly = Scrollbar(emp_frame, orient=VERTICAL)
        scrollx = Scrollbar(emp_frame, orient=HORIZONTAL)
        self.EmployeeTable = ttk.Treeview(emp_frame,
                                          columns=("eid", "name", "email", "gender", "contact", "dob", "doj", "utype", "salary"),
                                          yscrollcommand=scrolly.set, xscrollcommand=scrollx.set)
        scrollx.pack(side=BOTTOM, fill=X)
        scrolly.pack(side=RIGHT, fill=Y)
        scrollx.config(command=self.EmployeeTable.xview)
        scrolly.config(command=self.EmployeeTable.yview)

        for col in ("eid", "name", "email", "gender", "contact", "dob", "doj", "utype", "salary"):
            self.EmployeeTable.heading(col, text=col.upper())
            self.EmployeeTable.column(col, width=120)
        self.EmployeeTable["show"] = "headings"
        self.EmployeeTable.pack(fill=BOTH, expand=1)
        self.EmployeeTable.bind("<ButtonRelease-1>", self.get_data)
        self.show()

    # ---------------- Database Connection ----------------
    def connect_db(self):
        return mysql.connector.connect(
            host="localhost",
            user="root",
            password="2323",
            database="ims"
        )

    # ---------------- Validation ----------------
    def validate_fields(self):
        if self.var_emp_id.get() == "":
            messagebox.showerror("Error", "Employee ID is required", parent=self.root)
            return False
        if self.var_name.get() == "":
            messagebox.showerror("Error", "Name is required", parent=self.root)
            return False
        if not re.match(r"[^@]+@[^@]+\.[^@]+", self.var_email.get()):
            messagebox.showerror("Error", "Invalid Email format", parent=self.root)
            return False
        if self.var_gender.get() == "Select":
            messagebox.showerror("Error", "Please select Gender", parent=self.root)
            return False
        if not self.var_contact.get().isdigit() or len(self.var_contact.get()) != 10:
            messagebox.showerror("Error", "Contact must be a 10-digit number", parent=self.root)
            return False
        if self.var_utype.get() == "Select":
            messagebox.showerror("Error", "Please select User Type", parent=self.root)
            return False
        if not self.var_salary.get().replace('.', '', 1).isdigit():
            messagebox.showerror("Error", "Salary must be numeric", parent=self.root)
            return False

        # --- Date validation ---
        try:
            dob = datetime.strptime(self.var_dob.get(), "%d-%m-%Y")
            doj = datetime.strptime(self.var_doj.get(), "%d-%m-%Y")
        except ValueError:
            messagebox.showerror("Error", "Dates must be in DD-MM-YYYY format", parent=self.root)
            return False

        today = datetime.today()
        if dob >= today:
            messagebox.showerror("Error", "DOB cannot be today or future date", parent=self.root)
            return False
        if doj < dob:
            messagebox.showerror("Error", "DOJ cannot be before DOB", parent=self.root)
            return False
        if doj > today:
            messagebox.showerror("Error", "DOJ cannot be a future date", parent=self.root)
            return False

        return True

    # --- CRUD (same logic as before, unchanged) ---
    def add(self):
        if not self.validate_fields(): return
        con = self.connect_db()
        cur = con.cursor()
        try:
            cur.execute("SELECT * FROM employee WHERE eid=%s", (self.var_emp_id.get(),))
            if cur.fetchone():
                messagebox.showerror("Error", "Employee ID already exists", parent=self.root)
            else:
                cur.execute("""INSERT INTO employee(eid,name,email,gender,contact,dob,doj,utype,salary)
                               VALUES(%s,%s,%s,%s,%s,%s,%s,%s,%s)""",
                            (self.var_emp_id.get(), self.var_name.get(), self.var_email.get(),
                             self.var_gender.get(), self.var_contact.get(), self.var_dob.get(),
                             self.var_doj.get(), self.var_utype.get(), self.var_salary.get()))
                con.commit()
                messagebox.showinfo("Success", "Employee Added Successfully", parent=self.root)
                self.show(); self.clear()
        except Exception as ex:
            messagebox.showerror("Error", f"Error: {str(ex)}", parent=self.root)
        finally:
            con.close()

    def show(self):
        con = self.connect_db()
        cur = con.cursor()
        cur.execute("SELECT eid,name,email,gender,contact,dob,doj,utype,salary FROM employee")
        rows = cur.fetchall()
        self.EmployeeTable.delete(*self.EmployeeTable.get_children())
        for row in rows:
            self.EmployeeTable.insert('', END, values=row)
        con.close()

    def get_data(self, ev):
        f = self.EmployeeTable.focus()
        content = (self.EmployeeTable.item(f))
        row = content['values']
        if not row: return
        self.var_emp_id.set(row[0])
        self.var_name.set(row[1])
        self.var_email.set(row[2])
        self.var_gender.set(row[3])
        self.var_contact.set(row[4])
        self.var_dob.set(row[5])
        self.var_doj.set(row[6])
        self.var_utype.set(row[7])
        self.var_salary.set(row[8])

    def update(self):
        if not self.validate_fields(): return
        con = self.connect_db()
        cur = con.cursor()
        cur.execute("SELECT * FROM employee WHERE eid=%s", (self.var_emp_id.get(),))
        if cur.fetchone() is None:
            messagebox.showerror("Error", "Invalid Employee ID", parent=self.root)
        else:
            cur.execute("""UPDATE employee SET name=%s,email=%s,gender=%s,contact=%s,
                           dob=%s,doj=%s,utype=%s,salary=%s WHERE eid=%s""",
                        (self.var_name.get(), self.var_email.get(), self.var_gender.get(),
                         self.var_contact.get(), self.var_dob.get(), self.var_doj.get(),
                         self.var_utype.get(), self.var_salary.get(), self.var_emp_id.get()))
            con.commit()
            messagebox.showinfo("Success", "Employee Updated Successfully", parent=self.root)
            self.show()
        con.close()

    def delete(self):
        if self.var_emp_id.get() == "":
            messagebox.showerror("Error", "Employee ID required", parent=self.root)
            return
        con = self.connect_db()
        cur = con.cursor()
        cur.execute("SELECT * FROM employee WHERE eid=%s", (self.var_emp_id.get(),))
        if cur.fetchone() is None:
            messagebox.showerror("Error", "Invalid Employee ID", parent=self.root)
        else:
            if messagebox.askyesno("Confirm", "Delete this employee?", parent=self.root):
                cur.execute("DELETE FROM employee WHERE eid=%s", (self.var_emp_id.get(),))
                con.commit()
                messagebox.showinfo("Deleted", "Employee deleted successfully", parent=self.root)
                self.clear(); self.show()
        con.close()

    def clear(self):
        self.var_emp_id.set("")
        self.var_name.set("")
        self.var_email.set("")
        self.var_gender.set("Select")
        self.var_contact.set("")
        self.var_dob.set("")
        self.var_doj.set("")
        self.var_utype.set("Select")
        self.var_salary.set("")
        self.var_searchby.set("Select")
        self.var_searchtxt.set("")
        self.show()

    def search(self):
        if self.var_searchby.get() == "Select" or not self.var_searchtxt.get():
            messagebox.showerror("Error", "Select and enter a search term", parent=self.root)
            return
        con = self.connect_db()
        cur = con.cursor()
        cur.execute(f"SELECT eid,name,email,gender,contact,dob,doj,utype,salary FROM employee WHERE {self.var_searchby.get()} LIKE %s",
                    ('%' + self.var_searchtxt.get() + '%',))
        rows = cur.fetchall()
        self.EmployeeTable.delete(*self.EmployeeTable.get_children())
        for row in rows:
            self.EmployeeTable.insert('', END, values=row)
        con.close()

if __name__ == "__main__":
    root = Tk()
    obj = employeeClass(root)
    root.mainloop()
