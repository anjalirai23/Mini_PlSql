from tkinter import *
from tkinter import ttk, messagebox
from PIL import Image, ImageTk
import mysql.connector
import time
import os
from employee import employeeClass
from supplier import supplierClass
from category import categoryClass
from product import productClass

class IMS:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1350x700+100+50")
        self.root.title("Smart Inventory Management System")
        self.root.config(bg="#eef2f3")
        self.root.resizable(False, False)

        self.db_config = {
            'host': 'localhost',
            'user': 'root',
            'password': '2323',
            'database': 'ims'
        }

        base_dir = os.path.dirname(os.path.abspath(__file__))
        logo_path = os.path.join(base_dir, "images", "logo1.png")

        def safe_load(path, size=None):
            try:
                img = Image.open(path)
                if size:
                    img = img.resize(size, Image.LANCZOS)
                return ImageTk.PhotoImage(img)
            except Exception:
                return None

        self.logo_img = safe_load(logo_path, (50, 50))

        header_color = "#ff7b54"
        header = Frame(self.root, bg=header_color, height=60)
        header.pack(fill=X)

        if self.logo_img:
            Label(header, image=self.logo_img, bg=header_color).pack(side=LEFT, padx=15, pady=5)

        Label(header, text="SMART INVENTORY MANAGEMENT SYSTEM",
              font=("Poppins", 22, "bold"), fg="white", bg=header_color).pack(side=LEFT, padx=10)

        Button(header, text="Logout", command=self.root.destroy,
               font=("Poppins", 11, "bold"), bg="white", fg=header_color,
               activebackground="#f0f0f0", activeforeground=header_color,
               bd=0, relief=RIDGE, cursor="hand2", padx=15, pady=5).pack(side=RIGHT, padx=20)

        bar = Frame(self.root, bg="#4313ef", height=45)
        bar.pack(fill=X)

        self.lbl_welcome = Label(bar, text="Welcome, User!",
                                 font=("Poppins", 12), fg="#444", bg="#EFE11A")
        self.lbl_welcome.pack(side=LEFT, padx=25)

        self.lbl_time = Label(bar, font=("Poppins", 12, "bold"), fg="#444", bg="#EFE11A")
        self.lbl_time.pack(side=RIGHT, padx=25)

        main_frame = Frame(self.root, bg="#EA7C1B")
        main_frame.pack(fill=BOTH, expand=True)

        sidebar_bg = "#2c3e50"
        active_bg = "#2980b9"
        btn_fg = "#ecf0f1"

        sidebar = Frame(main_frame, bg=sidebar_bg, width=250)
        sidebar.pack(side=LEFT, fill=Y)
        sidebar.pack_propagate(0)

        def on_enter(e):
            if e.widget.cget('bg') != active_bg:
                e.widget.config(bg="#34495e")

        def on_leave(e):
            if e.widget.cget('bg') != active_bg:
                e.widget.config(bg=sidebar_bg)

        def create_button(text, command=None, is_active=False):
            bg = active_bg if is_active else sidebar_bg
            btn = Label(sidebar, text=text, font=("Poppins", 16, "bold"),
                        bg=bg, fg=btn_fg, anchor="w", padx=25, pady=15, cursor="hand2")
            btn.pack(fill=X)
            if not is_active and command:
                btn.bind("<Button-1>", lambda e: command())
                btn.bind("<Enter>", on_enter)
                btn.bind("<Leave>", on_leave)
            return btn

        self.btn_dash = create_button("🏠 Dashboard", is_active=True)
        self.btn_emp = create_button("👥 Employees", self.open_employee)
        self.btn_sup = create_button("📦 Suppliers", self.open_supplier)
        self.btn_cat = create_button("🗂 Category", self.open_category)
        self.btn_prod = create_button("🛒 Products", self.open_product)

        content = Frame(main_frame, bg="#5b88b4")
        content.pack(side=RIGHT, fill=BOTH, expand=True, padx=25, pady=20)

        Label(content, text="Dashboard Overview",
              font=("Poppins", 24, "bold"), fg="#ffffff", bg="#5b88b4").pack(anchor="w", pady=(0, 25))

        kpi_frame = Frame(content, bg="#eef2f3")
        kpi_frame.pack(fill=X, pady=(0, 20))

        def kpi_card(icon, text, color):
            card = Frame(kpi_frame, bg="white", bd=0, relief=RIDGE, width=240, height=130)
            card.pack(side=LEFT, fill=X, expand=True, padx=12)
            card.pack_propagate(0)
            Label(card, text=icon, font=("Poppins", 30), bg="white", fg=color).pack(pady=(10, 0))
            Label(card, text=text, font=("Poppins", 13, "bold"), bg="white", fg="#333").pack()
            lbl = Label(card, text="[ 0 ]", font=("Poppins", 20, "bold"), bg="white", fg=color)
            lbl.pack(pady=5)
            return lbl

        self.lbl_products = kpi_card("🛍", "Total Products", "#3da5d9")
        self.lbl_categories = kpi_card("🗂", "Total Categories", "#5cb85c")
        self.lbl_suppliers = kpi_card("🚚", "Total Suppliers", "#ff7b54")

        sys_frame = Frame(content, bg="white", bd=0, relief=RIDGE)
        sys_frame.pack(fill=BOTH, expand=True, pady=10)

        Label(sys_frame, text="📊 System Overview", font=("Poppins", 16, "bold"),
              bg="white", fg="#2c3e50").pack(anchor="w", padx=20, pady=10)

        self.txt_sys = Text(sys_frame, font=("Poppins", 11), bg="#f9f9f9", fg="#333",
                            relief=FLAT, height=10, wrap=WORD)
        self.txt_sys.pack(fill=BOTH, expand=True, padx=20, pady=(0, 20))
        self.txt_sys.insert(END, "Fetching database information...")

        self.update_dashboard()
        self.update_clock()

    def get_connection(self):
        try:
            return mysql.connector.connect(**self.db_config)
        except Exception as e:
            messagebox.showerror("Database Error", f"Cannot connect to MySQL:\n{str(e)}", parent=self.root)
            return None

    def open_employee(self): self.new_window(employeeClass)
    def open_supplier(self): self.new_window(supplierClass)
    def open_category(self): self.new_window(categoryClass)
    def open_product(self): self.new_window(productClass)

    def new_window(self, class_ref):
        win = Toplevel(self.root)
        class_ref(win)

    def update_dashboard(self):
        con = self.get_connection()
        if con is None:
            self.root.after(5000, self.update_dashboard)
            return
        cur = con.cursor()
        try:
            tables = ["product", "category", "supplier"]
            labels = [self.lbl_products, self.lbl_categories, self.lbl_suppliers]
            sys_summary = "\n📦 Database Summary\n-------------------------\n"
            for lbl, table in zip(labels, tables):
                cur.execute(f"SELECT COUNT(*) FROM {table}")
                count = cur.fetchone()[0]
                lbl.config(text=f"[ {count} ]")
                sys_summary += f"• {table.capitalize():<12} : {count}\n"
            sys_summary += "\n✅ Status: Database connection stable."
            self.txt_sys.delete("1.0", END)
            self.txt_sys.insert(END, sys_summary)
            self.root.after(5000, self.update_dashboard)
        except Exception as e:
            self.txt_sys.delete("1.0", END)
            self.txt_sys.insert(END, f"❌ Dashboard update failed:\n{str(e)}")
        finally:
            cur.close()
            con.close()

    def update_clock(self):
        current_time = time.strftime("%I:%M:%S %p")
        self.lbl_time.config(text=f"⏰ {current_time}")
        self.root.after(1000, self.update_clock)

if __name__ == "__main__":
    root = Tk()
    app = IMS(root)
    root.mainloop()
