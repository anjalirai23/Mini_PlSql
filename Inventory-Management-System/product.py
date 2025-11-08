from tkinter import *
from tkinter import ttk, messagebox
import mysql.connector
import re

class productClass:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1200x600+250+150")
        self.root.title("Inventory Management System | Manage Products")
        self.root.config(bg="#f9fafb")
        self.root.resizable(False, False)
        self.root.focus_force()

        # ---------------- Variables ----------------
        self.var_pid = StringVar()
        self.var_cat = StringVar()
        self.var_sup = StringVar()
        self.var_name = StringVar()
        self.var_price = StringVar()
        self.var_qty = StringVar()
        self.var_status = StringVar(value="Active")
        self.var_searchby = StringVar()
        self.var_searchtxt = StringVar()

        self.cat_list = []
        self.sup_list = []
        self.fetch_cat_sup()

        # ---------------- Title ----------------
        title = Label(self.root, text="Manage Product Details", font=("goudy old style", 26, "bold"),
                      bg="#184a45", fg="white", pady=10)
        title.pack(side=TOP, fill=X)

        # ---------------- Product Form Frame ----------------
        form_frame = Frame(self.root, bd=3, relief=RIDGE, bg="white")
        form_frame.place(x=20, y=90, width=500, height=480)

        lbl_title = Label(form_frame, text="Product Information",
                          font=("goudy old style", 18, "bold"), bg="#0f4d7d", fg="white")
        lbl_title.pack(side=TOP, fill=X)

        # --- Labels and Fields ---
        Label(form_frame, text="Category", font=("goudy old style", 16), bg="white").place(x=30, y=60)
        self.cmb_cat = ttk.Combobox(form_frame, textvariable=self.var_cat, values=self.cat_list,
                                    state='readonly', justify=CENTER, font=("goudy old style", 14))
        self.cmb_cat.place(x=180, y=60, width=250)

        Label(form_frame, text="Supplier", font=("goudy old style", 16), bg="white").place(x=30, y=110)
        self.cmb_sup = ttk.Combobox(form_frame, textvariable=self.var_sup, values=self.sup_list,
                                    state='readonly', justify=CENTER, font=("goudy old style", 14))
        self.cmb_sup.place(x=180, y=110, width=250)

        Label(form_frame, text="Name", font=("goudy old style", 16), bg="white").place(x=30, y=160)
        self.txt_name = Entry(form_frame, textvariable=self.var_name, font=("goudy old style", 14),
                              bg="#f7f7f7").place(x=180, y=160, width=250)

        Label(form_frame, text="Price (₹)", font=("goudy old style", 16), bg="white").place(x=30, y=210)
        self.txt_price = Entry(form_frame, textvariable=self.var_price, font=("goudy old style", 14),
                               bg="#f7f7f7").place(x=180, y=210, width=250)

        Label(form_frame, text="Quantity", font=("goudy old style", 16), bg="white").place(x=30, y=260)
        self.txt_qty = Entry(form_frame, textvariable=self.var_qty, font=("goudy old style", 14),
                             bg="#f7f7f7").place(x=180, y=260, width=250)

        Label(form_frame, text="Status", font=("goudy old style", 16), bg="white").place(x=30, y=310)
        self.cmb_status = ttk.Combobox(form_frame, textvariable=self.var_status,
                                       values=("Active", "Inactive"), state='readonly',
                                       justify=CENTER, font=("goudy old style", 14))
        self.cmb_status.place(x=180, y=310, width=250)
        self.cmb_status.current(0)

        # --- Validation Label ---
        self.lbl_msg = Label(form_frame, text="", font=("goudy old style", 12), fg="red", bg="white")
        self.lbl_msg.place(x=30, y=350)

        # --- Buttons ---
        Button(form_frame, text="Save", command=self.add, font=("goudy old style", 15, "bold"),
               bg="#2196f3", fg="white", cursor="hand2").place(x=25, y=390, width=100, height=40)
        Button(form_frame, text="Update", command=self.update, font=("goudy old style", 15, "bold"),
               bg="#4caf50", fg="white", cursor="hand2").place(x=140, y=390, width=100, height=40)
        Button(form_frame, text="Delete", command=self.delete, font=("goudy old style", 15, "bold"),
               bg="#f44336", fg="white", cursor="hand2").place(x=255, y=390, width=100, height=40)
        Button(form_frame, text="Clear", command=self.clear, font=("goudy old style", 15, "bold"),
               bg="#607d8b", fg="white", cursor="hand2").place(x=370, y=390, width=100, height=40)

        # ---------------- Search Frame ----------------
        SearchFrame = LabelFrame(self.root, text="Search Product",
                                 font=("goudy old style", 12, "bold"), bd=3, relief=RIDGE, bg="white")
        SearchFrame.place(x=540, y=90, width=640, height=80)

        cmb_search = ttk.Combobox(SearchFrame, textvariable=self.var_searchby,
                                  values=("Select", "Category", "Supplier", "name"),
                                  state='readonly', justify=CENTER, font=("goudy old style", 14))
        cmb_search.place(x=20, y=15, width=180)
        cmb_search.current(0)

        txt_search = Entry(SearchFrame, textvariable=self.var_searchtxt,
                           font=("goudy old style", 14), bg="#f7f7f7")
        txt_search.place(x=220, y=15, width=200)

        Button(SearchFrame, text="Search", command=self.search,
               font=("goudy old style", 14, "bold"), bg="#4caf50", fg="white",
               cursor="hand2").place(x=440, y=12, width=170, height=35)

        # ---------------- Product Table ----------------
        table_frame = Frame(self.root, bd=3, relief=RIDGE)
        table_frame.place(x=540, y=180, width=640, height=390)

        scrolly = Scrollbar(table_frame, orient=VERTICAL)
        scrollx = Scrollbar(table_frame, orient=HORIZONTAL)
        self.ProductTable = ttk.Treeview(table_frame,
                                         columns=("pid", "Category", "Supplier", "name", "price", "qty", "status"),
                                         yscrollcommand=scrolly.set, xscrollcommand=scrollx.set)
        scrollx.pack(side=BOTTOM, fill=X)
        scrolly.pack(side=RIGHT, fill=Y)
        scrollx.config(command=self.ProductTable.xview)
        scrolly.config(command=self.ProductTable.yview)

        for col, text in zip(("pid", "Category", "Supplier", "name", "price", "qty", "status"),
                             ("P ID", "Category", "Supplier", "Name", "Price", "Quantity", "Status")):
            self.ProductTable.heading(col, text=text)
            self.ProductTable.column(col, width=100)
        self.ProductTable["show"] = "headings"

        self.ProductTable.pack(fill=BOTH, expand=1)
        self.ProductTable.bind("<ButtonRelease-1>", self.get_data)
        self.show()

    # ---------------- Database Connection ----------------
    def connect_db(self):
        return mysql.connector.connect(
            host="localhost",
            user="root",
            password="2323",  # your password
            database="ims"
        )

    # ---------------- Fetch Category & Supplier ----------------
    def fetch_cat_sup(self):
        self.cat_list = ["Select"]
        self.sup_list = ["Select"]
        try:
            con = self.connect_db()
            cur = con.cursor()
            cur.execute("SELECT name FROM category")
            self.cat_list += [i[0] for i in cur.fetchall()]
            cur.execute("SELECT name FROM supplier")
            self.sup_list += [i[0] for i in cur.fetchall()]
            cur.close()
            con.close()
        except Exception as ex:
            messagebox.showerror("Error", f"Database Error: {str(ex)}")

    # ---------------- Validation ----------------
    def validate_product(self):
        name = self.var_name.get().strip()
        price = self.var_price.get().strip()
        qty = self.var_qty.get().strip()

        if self.var_cat.get() == "Select" or self.var_sup.get() == "Select":
            self.lbl_msg.config(text="Category and Supplier are required.")
            return False
        if name == "":
            self.lbl_msg.config(text="Product name is required.")
            return False
        if not re.match(r"^[A-Za-z0-9 ]+$", name):
            self.lbl_msg.config(text="Name can only contain letters, numbers, and spaces.")
            return False
        if price == "" or not price.replace('.', '', 1).isdigit():
            self.lbl_msg.config(text="Enter a valid numeric price.")
            return False
        if qty == "" or not qty.isdigit():
            self.lbl_msg.config(text="Quantity must be an integer.")
            return False

        self.lbl_msg.config(text="")
        return True

    # ---------------- Add Product ----------------
    def add(self):
        if not self.validate_product():
            return
        try:
            con = self.connect_db()
            cur = con.cursor()
            cur.execute("SELECT * FROM product WHERE name=%s", (self.var_name.get(),))
            if cur.fetchone():
                messagebox.showerror("Error", "Product already exists!", parent=self.root)
            else:
                cur.execute("""INSERT INTO product (Category, Supplier, name, price, qty, status)
                               VALUES (%s, %s, %s, %s, %s, %s)""",
                            (self.var_cat.get(), self.var_sup.get(), self.var_name.get(),
                             self.var_price.get(), self.var_qty.get(), self.var_status.get()))
                con.commit()
                messagebox.showinfo("Success", "✅ Product added successfully!", parent=self.root)
                self.clear()
            cur.close()
            con.close()
        except Exception as ex:
            messagebox.showerror("Error", f"Database Error: {str(ex)}", parent=self.root)

    # ---------------- Show All Products ----------------
    def show(self):
        try:
            con = self.connect_db()
            cur = con.cursor()
            cur.execute("SELECT * FROM product ORDER BY pid ASC")
            rows = cur.fetchall()
            self.ProductTable.delete(*self.ProductTable.get_children())
            for row in rows:
                self.ProductTable.insert('', END, values=row)
            cur.close()
            con.close()
        except Exception as ex:
            messagebox.showerror("Error", f"Database Error: {str(ex)}")

    # ---------------- Get Data ----------------
    def get_data(self, ev):
        f = self.ProductTable.focus()
        content = self.ProductTable.item(f)
        row = content['values']
        if row:
            self.var_pid.set(row[0])
            self.var_cat.set(row[1])
            self.var_sup.set(row[2])
            self.var_name.set(row[3])
            self.var_price.set(row[4])
            self.var_qty.set(row[5])
            self.var_status.set(row[6])

    # ---------------- Update ----------------
    def update(self):
        if self.var_pid.get() == "":
            messagebox.showerror("Error", "Select a product from the list.", parent=self.root)
            return
        if not self.validate_product():
            return
        try:
            con = self.connect_db()
            cur = con.cursor()
            cur.execute("""UPDATE product SET Category=%s, Supplier=%s, name=%s, price=%s, qty=%s, status=%s
                           WHERE pid=%s""",
                        (self.var_cat.get(), self.var_sup.get(), self.var_name.get(),
                         self.var_price.get(), self.var_qty.get(), self.var_status.get(), self.var_pid.get()))
            con.commit()
            messagebox.showinfo("Success", "✅ Product updated successfully!", parent=self.root)
            self.show()
            cur.close()
            con.close()
        except Exception as ex:
            messagebox.showerror("Error", f"Database Error: {str(ex)}", parent=self.root)

    # ---------------- Delete ----------------
    def delete(self):
        if self.var_pid.get() == "":
            messagebox.showerror("Error", "Select a product to delete.", parent=self.root)
            return
        confirm = messagebox.askyesno("Confirm Delete", "Are you sure you want to delete this product?", parent=self.root)
        if not confirm:
            return
        try:
            con = self.connect_db()
            cur = con.cursor()
            cur.execute("DELETE FROM product WHERE pid=%s", (self.var_pid.get(),))
            con.commit()
            messagebox.showinfo("Deleted", "🗑 Product deleted successfully.", parent=self.root)
            self.clear()
            cur.close()
            con.close()
        except Exception as ex:
            messagebox.showerror("Error", f"Database Error: {str(ex)}", parent=self.root)

    # ---------------- Clear ----------------
    def clear(self):
        self.var_pid.set("")
        self.var_cat.set("Select")
        self.var_sup.set("Select")
        self.var_name.set("")
        self.var_price.set("")
        self.var_qty.set("")
        self.var_status.set("Active")
        self.var_searchtxt.set("")
        self.var_searchby.set("Select")
        self.lbl_msg.config(text="")
        self.show()

    # ---------------- Search ----------------
    def search(self):
        if self.var_searchby.get() == "Select":
            messagebox.showerror("Error", "Select search category", parent=self.root)
            return
        if self.var_searchtxt.get() == "":
            messagebox.showerror("Error", "Enter search keyword", parent=self.root)
            return
        try:
            con = self.connect_db()
            cur = con.cursor()
            query = f"SELECT * FROM product WHERE {self.var_searchby.get()} LIKE %s"
            cur.execute(query, ('%' + self.var_searchtxt.get() + '%',))
            rows = cur.fetchall()
            self.ProductTable.delete(*self.ProductTable.get_children())
            if rows:
                for row in rows:
                    self.ProductTable.insert('', END, values=row)
            else:
                messagebox.showinfo("No Results", "No matching records found.", parent=self.root)
            cur.close()
            con.close()
        except Exception as ex:
            messagebox.showerror("Error", f"Database Error: {str(ex)}", parent=self.root)


if __name__ == "__main__":
    root = Tk()
    obj = productClass(root)
    root.mainloop()
