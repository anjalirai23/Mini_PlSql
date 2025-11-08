from tkinter import *
from tkinter import ttk, messagebox
from PIL import Image, ImageTk
import mysql.connector
import re  # ✅ For validation regex

class supplierClass:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1150x550+300+200")
        self.root.title("Smart Inventory Management System | Supplier Module")
        self.root.config(bg="#f5f7fa")
        self.root.resizable(False, False)
        self.root.focus_force()

        # ================= Variables ===================
        self.var_searchtxt = StringVar()
        self.var_sup_invoice = StringVar()
        self.var_name = StringVar()
        self.var_contact = StringVar()

        # ================= Header ===================
        header_frame = Frame(self.root, bg="#005f73", height=60)
        header_frame.pack(fill=X)

        Label(header_frame, text="Supplier Management",
              font=("Poppins", 20, "bold"), bg="#005f73", fg="white").pack(side=LEFT, padx=20, pady=10)
        Button(header_frame, text="⟳ Refresh", command=self.show, font=("Poppins", 11, "bold"),
               bg="#94d2bd", fg="#023047", cursor="hand2", bd=0, relief=RIDGE).pack(side=RIGHT, padx=15, pady=10)

        # ================= Search Frame ===================
        search_frame = Frame(self.root, bg="white", bd=1, relief=SOLID)
        search_frame.place(x=700, y=80, width=410, height=60)

        Label(search_frame, text="Search by Invoice No:", font=("Poppins", 11, "bold"),
              bg="white", fg="#023047").place(x=10, y=10)
        txt_search = Entry(search_frame, textvariable=self.var_searchtxt,
                           font=("Poppins", 11), bg="#f1faee", relief=FLAT)
        txt_search.place(x=200, y=10, width=120, height=25)
        Button(search_frame, text="Search", command=self.search, font=("Poppins", 10, "bold"),
               bg="#0077b6", fg="white", cursor="hand2", bd=0).place(x=330, y=10, width=70, height=25)

        # ================= Form Frame ===================
        form_frame = Frame(self.root, bg="white", bd=2, relief=GROOVE)
        form_frame.place(x=40, y=80, width=630, height=400)

        Label(form_frame, text="Supplier Details", font=("Poppins", 16, "bold"),
              bg="#219ebc", fg="white").pack(fill=X)

        form_content = Frame(form_frame, bg="white")
        form_content.pack(fill=BOTH, expand=True, padx=20, pady=20)

        # --- Row 1 ---
        Label(form_content, text="Invoice No.", font=("Poppins", 12, "bold"), bg="white").grid(row=0, column=0, sticky="w", pady=10)
        Entry(form_content, textvariable=self.var_sup_invoice, font=("Poppins", 12), bg="#edf6f9").grid(row=0, column=1, padx=10, pady=10, sticky="ew")

        # --- Row 2 ---
        Label(form_content, text="Name", font=("Poppins", 12, "bold"), bg="white").grid(row=1, column=0, sticky="w", pady=10)
        Entry(form_content, textvariable=self.var_name, font=("Poppins", 12), bg="#edf6f9").grid(row=1, column=1, padx=10, pady=10, sticky="ew")

        # --- Row 3 ---
        Label(form_content, text="Contact", font=("Poppins", 12, "bold"), bg="white").grid(row=2, column=0, sticky="w", pady=10)
        Entry(form_content, textvariable=self.var_contact, font=("Poppins", 12), bg="#edf6f9").grid(row=2, column=1, padx=10, pady=10, sticky="ew")

        # --- Row 4 ---
        Label(form_content, text="Description", font=("Poppins", 12, "bold"), bg="white").grid(row=3, column=0, sticky="nw", pady=10)
        self.txt_desc = Text(form_content, font=("Poppins", 12), bg="#edf6f9", height=4, width=40)
        self.txt_desc.grid(row=3, column=1, padx=10, pady=10, sticky="ew")

        # --- Action Buttons ---
        action_frame = Frame(form_content, bg="white")
        action_frame.grid(row=4, column=0, columnspan=2, pady=20)

        Button(action_frame, text="Save", command=self.add, bg="#0077b6", fg="white",
               font=("Poppins", 11, "bold"), cursor="hand2", width=10).pack(side=LEFT, padx=10)
        Button(action_frame, text="Update", command=self.update, bg="#2a9d8f", fg="white",
               font=("Poppins", 11, "bold"), cursor="hand2", width=10).pack(side=LEFT, padx=10)
        Button(action_frame, text="Delete", command=self.delete, bg="#e63946", fg="white",
               font=("Poppins", 11, "bold"), cursor="hand2", width=10).pack(side=LEFT, padx=10)
        Button(action_frame, text="Clear", command=self.clear, bg="#6c757d", fg="white",
               font=("Poppins", 11, "bold"), cursor="hand2", width=10).pack(side=LEFT, padx=10)

        # ================= Table Frame ===================
        table_frame = Frame(self.root, bd=2, relief=RIDGE, bg="white")
        table_frame.place(x=700, y=160, width=410, height=320)

        Label(table_frame, text="Supplier Records", font=("Poppins", 14, "bold"), bg="#219ebc", fg="white").pack(fill=X)

        style = ttk.Style()
        style.configure("Treeview", font=("Poppins", 10), rowheight=28, background="white", fieldbackground="white")
        style.map("Treeview", background=[("selected", "#90e0ef")])

        scroll_y = Scrollbar(table_frame, orient=VERTICAL)
        scroll_x = Scrollbar(table_frame, orient=HORIZONTAL)

        self.SupplierTable = ttk.Treeview(
            table_frame, columns=("invoice", "name", "contact", "description"),
            yscrollcommand=scroll_y.set, xscrollcommand=scroll_x.set
        )

        scroll_x.pack(side=BOTTOM, fill=X)
        scroll_y.pack(side=RIGHT, fill=Y)
        scroll_x.config(command=self.SupplierTable.xview)
        scroll_y.config(command=self.SupplierTable.yview)

        self.SupplierTable.heading("invoice", text="Invoice No")
        self.SupplierTable.heading("name", text="Name")
        self.SupplierTable.heading("contact", text="Contact")
        self.SupplierTable.heading("description", text="Description")
        self.SupplierTable["show"] = "headings"

        self.SupplierTable.column("invoice", width=90)
        self.SupplierTable.column("name", width=100)
        self.SupplierTable.column("contact", width=100)
        self.SupplierTable.column("description", width=120)
        self.SupplierTable.pack(fill=BOTH, expand=1, padx=2, pady=2)
        self.SupplierTable.bind("<ButtonRelease-1>", self.get_data)

        self.show()

    # ================= Database ===================
    def connect_db(self):
        return mysql.connector.connect(
            host="localhost",
            user="root",
            password="2323",
            database="ims"
        )

    # ================= VALIDATION ===================
    def validate_inputs(self):
        if not self.var_sup_invoice.get().strip():
            messagebox.showerror("Validation Error", "Invoice number is required!", parent=self.root)
            return False
        if not self.var_sup_invoice.get().isdigit():
            messagebox.showerror("Validation Error", "Invoice number must be numeric!", parent=self.root)
            return False
        if not self.var_name.get().strip():
            messagebox.showerror("Validation Error", "Supplier name is required!", parent=self.root)
            return False
        if not re.match(r"^[A-Za-z ]+$", self.var_name.get().strip()):
            messagebox.showerror("Validation Error", "Name can contain only alphabets and spaces!", parent=self.root)
            return False
        if not self.var_contact.get().strip():
            messagebox.showerror("Validation Error", "Contact number is required!", parent=self.root)
            return False
        if not re.match(r"^[0-9]{10}$", self.var_contact.get().strip()):
            messagebox.showerror("Validation Error", "Contact number must be a valid 10-digit number!", parent=self.root)
            return False
        if len(self.txt_desc.get("1.0", END).strip()) > 200:
            messagebox.showerror("Validation Error", "Description cannot exceed 200 characters!", parent=self.root)
            return False
        return True

    # ================= CRUD ===================
    def add(self):
        if not self.validate_inputs():
            return
        con = self.connect_db()
        cur = con.cursor()
        try:
            cur.execute("SELECT * FROM supplier WHERE invoice=%s", (self.var_sup_invoice.get(),))
            row = cur.fetchone()
            if row:
                messagebox.showerror("Error", "Invoice already exists!", parent=self.root)
            else:
                cur.execute(
                    "INSERT INTO supplier (invoice, name, contact, description) VALUES (%s, %s, %s, %s)",
                    (self.var_sup_invoice.get(), self.var_name.get(), self.var_contact.get(),
                     self.txt_desc.get('1.0', END))
                )
                con.commit()
                self.show()
                self.clear()
                messagebox.showinfo("Success", "Supplier added successfully!", parent=self.root)
        except Exception as ex:
            messagebox.showerror("Error", str(ex), parent=self.root)
        finally:
            con.close()

    def show(self):
        con = self.connect_db()
        cur = con.cursor()
        try:
            cur.execute("SELECT * FROM supplier")
            rows = cur.fetchall()
            self.SupplierTable.delete(*self.SupplierTable.get_children())
            for row in rows:
                self.SupplierTable.insert('', END, values=row)
        except Exception as ex:
            messagebox.showerror("Error", str(ex), parent=self.root)
        finally:
            con.close()

    def get_data(self, ev):
        f = self.SupplierTable.focus()
        content = self.SupplierTable.item(f)
        row = content["values"]
        if row:
            self.var_sup_invoice.set(row[0])
            self.var_name.set(row[1])
            self.var_contact.set(row[2])
            self.txt_desc.delete('1.0', END)
            self.txt_desc.insert(END, row[3])

    def update(self):
        if not self.validate_inputs():
            return
        con = self.connect_db()
        cur = con.cursor()
        try:
            cur.execute("SELECT * FROM supplier WHERE invoice=%s", (self.var_sup_invoice.get(),))
            row = cur.fetchone()
            if not row:
                messagebox.showerror("Error", "Invalid Invoice No.", parent=self.root)
            else:
                cur.execute(
                    "UPDATE supplier SET name=%s, contact=%s, description=%s WHERE invoice=%s",
                    (self.var_name.get(), self.var_contact.get(),
                     self.txt_desc.get('1.0', END), self.var_sup_invoice.get())
                )
                con.commit()
                self.show()
                messagebox.showinfo("Updated", "Supplier updated successfully!", parent=self.root)
        except Exception as ex:
            messagebox.showerror("Error", str(ex), parent=self.root)
        finally:
            con.close()

    def delete(self):
        con = self.connect_db()
        cur = con.cursor()
        try:
            if self.var_sup_invoice.get() == "":
                messagebox.showerror("Error", "Invoice must be required", parent=self.root)
                return
            cur.execute("SELECT * FROM supplier WHERE invoice=%s", (self.var_sup_invoice.get(),))
            row = cur.fetchone()
            if not row:
                messagebox.showerror("Error", "Invalid Invoice No.", parent=self.root)
            else:
                if messagebox.askyesno("Confirm", "Delete this supplier?", parent=self.root):
                    cur.execute("DELETE FROM supplier WHERE invoice=%s", (self.var_sup_invoice.get(),))
                    con.commit()
                    self.show()
                    self.clear()
                    messagebox.showinfo("Deleted", "Supplier deleted successfully!", parent=self.root)
        except Exception as ex:
            messagebox.showerror("Error", str(ex), parent=self.root)
        finally:
            con.close()

    def clear(self):
        self.var_sup_invoice.set("")
        self.var_name.set("")
        self.var_contact.set("")
        self.var_searchtxt.set("")
        self.txt_desc.delete('1.0', END)
        self.show()

    def search(self):
        con = self.connect_db()
        cur = con.cursor()
        try:
            if not self.var_searchtxt.get().isdigit():
                messagebox.showerror("Error", "Enter valid numeric invoice number", parent=self.root)
                return
            cur.execute("SELECT * FROM supplier WHERE invoice=%s", (self.var_searchtxt.get(),))
            row = cur.fetchone()
            self.SupplierTable.delete(*self.SupplierTable.get_children())
            if row:
                self.SupplierTable.insert('', END, values=row)
            else:
                messagebox.showerror("Error", "No record found", parent=self.root)
        except Exception as ex:
            messagebox.showerror("Error", str(ex), parent=self.root)
        finally:
            con.close()


if __name__ == "__main__":
    root = Tk()
    obj = supplierClass(root)
    root.mainloop()
