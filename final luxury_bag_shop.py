import tkinter as tk

from tkinter import messagebox, simpledialog
from decimal import Decimal

spinner_animation_id = None
current_theme = "dark"

import pymysql
import hashlib

root = tk.Tk()
toggle_text = tk.StringVar()
toggle_text.set("🌙 Dark Mode")
root.configure(bg="#1e1e1e")
root.geometry("400x300")
root.title("Luxury Bag Shop")


def connect_db():
    return pymysql.connect(
        host="localhost",
        user="root",
        password="",
        database="luxury_bags"
    )


cart = []
products = []

current_user_id = None  # Global variable at the top of your code

from tkinter import ttk


def apply_theme(widget):
    bg_color = "#1e1e1e" if current_theme == "dark" else "#ffffff"
    fg_color = "white" if current_theme == "dark" else "black"
    
    try:
        widget.configure(bg=bg_color)
    except tk.TclError:
        pass
    
    for child in widget.winfo_children():
        try:
            child.configure(bg=bg_color, fg=fg_color)
        except tk.TclError:
            continue  # If configure raises an exception, skip this child


def toggle_theme():
    global current_theme
    current_theme = "light" if current_theme == "dark" else "dark"
    apply_theme(root)
    # update toggle button text
    if current_theme == "dark":
        toggle_text.set("🌙 Dark Mode")
    else:
        toggle_text.set("☀️ Light Mode")


def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()


def show_landing_page():
    clear_window()
    root.configure(bg="#1e1e1e")  # Dark background
    
    global cart
    cart.clear()
    
    top_frame = tk.Frame(root, bg="#1e1e1e")
    top_frame.pack(fill="x", pady=(10, 0), padx=10)
    
    tk.Label(root, text="👜 Luxury Bag Shop", font=("Segoe Script", 24, "bold"),
             bg="#1e1e1e", fg="#d4af37").pack(pady=40)
    
    tk.Label(root, text="Welcome! Please choose an option below:",
             font=("Segoe UI", 14), bg="#1e1e1e", fg="white").pack(pady=10)
    
    # Centered horizontal frame
    button_frame = tk.Frame(root, bg="#1e1e1e")
    button_frame.pack(pady=30)
    
    tk.Button(button_frame, text="🔐 Login", width=20, height=3,
              font=("Helvetica", 14, "bold"),
              bg="#333", fg="#d4af37",
              activebackground="#555", activeforeground="#d4af37",
              command=login_page).pack(side=tk.LEFT, padx=30)
    
    tk.Button(button_frame, text="📝 Register", width=20, height=3,
              font=("Helvetica", 14, "bold"),
              bg="#333", fg="#d4af37",
              activebackground="#555", activeforeground="#d4af37",
              command=register_page).pack(side=tk.LEFT, padx=30)
    tk.Button(root, text="🔙 Back", font=("Segoe UI", 11),
              bg="#222", fg="#d4af37", width=20,
              activebackground="#444", activeforeground="#d4af37",
              command=show_mode_selection).pack(pady=10)


def clear_window():
    for widget in root.winfo_children():
        widget.destroy()


spinner_animation_id = None
spinner_index = 0
spinner_frames = ["⠋", "⠙", "⠸", "⠴", "⠦", "⠇"]


def go_to_mode_selection():
    global spinner_animation_id
    if spinner_animation_id:
        root.after_cancel(spinner_animation_id)
    show_mode_selection()


def show_splash_screen():
    clear_window()
    root.configure(bg="#1e1e1e")
    
    tk.Label(root, text="👜 Luxury Bag Shop", font=("Segoe Script", 30, "italic"),
             bg="#1e1e1e", fg="#d4af37").pack(pady=60)
    
    tk.Label(root, text="Mabuhay! ✨", font=("Segoe UI", 20, "italic"),
             bg="#1e1e1e", fg="white").pack(pady=5)
    
    spinner_label = tk.Label(root, text="", font=("Arial", 50),
                             bg="#1e1e1e", fg="#d4af37")
    spinner_label.pack(pady=80)
    
    def animate_spinner():
        global spinner_index, spinner_animation_id
        spinner_label.config(text=spinner_frames[spinner_index])
        spinner_index = (spinner_index + 1) % len(spinner_frames)
        spinner_animation_id = root.after(120, animate_spinner)
    
    animate_spinner()
    root.after(4000, go_to_mode_selection)


def show_mode_selection():
    clear_window()
    root.configure(bg="#1e1e1e")
    
    top_frame = tk.Frame(root, bg="#1e1e1e")
    top_frame.pack(fill="x", pady=(10, 0), padx=10)
    
    tk.Label(root, text="👜 Luxury Bag Shop", font=("Georgia", 24, "bold"),
             bg="#1e1e1e", fg="white").pack(pady=30)
    
    tk.Label(root, text="Mabuhay! ✨", font=("Segoe UI", 16, "italic"),
             bg="#1e1e1e", fg="#d4af37").pack(pady=5)
    
    tk.Label(root, text="Select Mode", font=("Arial", 13),
             bg="#1e1e1e", fg="gray").pack(pady=10)
    
    # 🔲 Centered horizontal frame for buttons
    button_frame = tk.Frame(root, bg="#1e1e1e")
    button_frame.pack(pady=40)
    
    tk.Button(button_frame, text="👤 User", width=20, height=3,
              font=("Helvetica", 20, "bold"),
              bg="#333", fg="#d4af37",
              activebackground="#555", activeforeground="#d4af37",
              command=show_landing_page).pack(side=tk.LEFT, padx=30)
    
    tk.Button(button_frame, text="🛠️ Admin", width=20, height=3,
              font=("Helvetica", 20, "bold"),
              bg="#333", fg="#d4af37",
              activebackground="#555", activeforeground="#d4af37",
              command=admin_login_page).pack(side=tk.LEFT, padx=30)


def admin_login_page():
    clear_window()
    root.configure(bg="#1e1e1e")
    top_frame = tk.Frame(root, bg="#1e1e1e")
    top_frame.pack(fill="x", pady=(10, 0), padx=10)
    
    # 🟡 Header
    tk.Label(root, text="🔐 Admin Login", font=("Segoe Script", 30, "bold"),
             fg="#d4af37", bg="#1e1e1e").pack(pady=(20, 10))
    tk.Label(root, text="Hello! ADMIN Welcome Back✨",
             font=("Comic Sans MS", 15, "bold"),
             fg="#d4af37", bg="#1e1e1e").pack(pady=(10, 5))
    
    # 📋 Form Frame
    form_frame = tk.Frame(root, bg="#1e1e1e")
    form_frame.pack(pady=10)
    
    # Username
    tk.Label(form_frame, text="Username", font=("Segoe UI", 11), fg="white", bg="#1e1e1e").pack()
    username_entry = tk.Entry(form_frame, font=("Segoe UI", 11), width=30)
    username_entry.pack(pady=5)
    
    # Password
    tk.Label(form_frame, text="Password", font=("Segoe UI", 11), fg="white", bg="#1e1e1e").pack()
    password_entry = tk.Entry(form_frame, show="*", font=("Segoe UI", 11), width=30)
    password_entry.pack(pady=5)
    
    # 👁 Show Password Checkbox
    def toggle_password():
        if show_pw_var.get():
            password_entry.config(show="")
        else:
            password_entry.config(show="*")
    
    show_pw_var = tk.BooleanVar()
    tk.Checkbutton(form_frame, text="Show Password", variable=show_pw_var,
                   command=toggle_password, fg="white", bg="#1e1e1e").pack(pady=5)
    
    # 🧠 Submit Function
    def submit_admin_login():
        global current_user_id
        username = username_entry.get()
        password = password_entry.get()
        
        if not username or not password:
            messagebox.showwarning("Input Error", "Please enter admin username and password.")
            return
        
        hashed = hash_password(password)
        conn = connect_db()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM users WHERE username=%s AND password=%s AND is_admin=1", (username, hashed))
        user = cursor.fetchone()
        conn.close()
        
        if user:
            current_user_id = user[0]
            messagebox.showinfo("Login Success", f"Welcome Admin {username}!")
            show_admin_dashboard()
        else:
            messagebox.showerror("Access Denied", "Invalid admin credentials.")
    
    # 🔘 Button Frame
    btn_frame = tk.Frame(root, bg="#1e1e1e")
    btn_frame.pack(pady=20)
    
    tk.Button(btn_frame, text="✅ Login", bg="#0a0", fg="white",
              font=("Segoe UI", 11, "bold"), width=20,
              activebackground="#0d0", command=submit_admin_login).pack(pady=5)
    
    tk.Button(btn_frame, text="🔙 Back", bg="#444", fg="white",
              font=("Segoe UI", 10), width=20,
              activebackground="#666", command=show_mode_selection).pack(pady=5)


def register_page():
    clear_window()
    root.configure(bg="#1e1e1e")  # Dark background
    
    tk.Label(root, text="Hi! Register to begin your stylish journey, bes! 💼✨",
             font=("Lucida Handwriting", 12, "italic"),
             fg="#d4af37", bg="#1e1e1e").pack(pady=(10, 5))
    
    tk.Label(root, text="📝 Register Account",
             font=("Century Gothic", 20, "bold"),
             fg="white", bg="#1e1e1e").pack(pady=(5, 20))
    
    # Entry Fields
    form_frame = tk.Frame(root, bg="#1e1e1e")
    form_frame.pack()
    
    # Username
    tk.Label(form_frame, text="Username", font=("Segoe UI", 11), bg="#1e1e1e", fg="white").pack(pady=2)
    username_entry = tk.Entry(form_frame, font=("Segoe UI", 11), width=30)
    username_entry.pack(pady=2)
    
    # Email
    tk.Label(form_frame, text="Email", font=("Segoe UI", 11), bg="#1e1e1e", fg="white").pack(pady=2)
    email_entry = tk.Entry(form_frame, font=("Segoe UI", 11), width=30)
    email_entry.pack(pady=2)
    
    # Password
    tk.Label(form_frame, text="Password", font=("Segoe UI", 11), bg="#1e1e1e", fg="white").pack(pady=2)
    password_entry = tk.Entry(form_frame, show="*", font=("Segoe UI", 11), width=30)
    password_entry.pack(pady=2)
    
    # Confirm Password
    tk.Label(form_frame, text="Confirm Password", font=("Segoe UI", 11), bg="#1e1e1e", fg="white").pack(pady=2)
    confirm_entry = tk.Entry(form_frame, show="*", font=("Segoe UI", 11), width=30)
    confirm_entry.pack(pady=(2, 10))
    
    # Submit function
    def submit_register():
        username = username_entry.get()
        email = email_entry.get()
        password = password_entry.get()
        confirm = confirm_entry.get()
        
        if not username or not email or not password or not confirm:
            messagebox.showerror("Error", "All fields are required.")
            return
        
        if password != confirm:
            messagebox.showerror("Error", "Passwords do not match.")
            return
        
        hashed = hash_password(password)
        conn = connect_db()
        cursor = conn.cursor()
        try:
            cursor.execute("INSERT INTO users (username, password, email) VALUES (%s, %s, %s)",
                           (username, hashed, email))
            conn.commit()
            messagebox.showinfo("Success", "Registration successful!")
            current_user = username
            show_user_dashboard()
        except pymysql.err.IntegrityError:
            messagebox.showerror("Error", "Username or email already exists.")
        finally:
            conn.close()
    
    # Buttons
    btn_frame = tk.Frame(root, bg="#1e1e1e")
    btn_frame.pack(pady=15)
    
    tk.Button(btn_frame, text="✅ Register", font=("Segoe UI", 11, "bold"),
              bg="#333", fg="white", width=20,
              activebackground="#555", command=submit_register).pack(pady=5)
    
    tk.Button(btn_frame, text="🔙 Back", font=("Segoe UI", 11),
              bg="#222", fg="white", width=20,
              activebackground="#444", command=show_landing_page).pack(pady=5)
    
    tk.Label(root, text="Already have an account?", font=("Arial", 10), fg="gray", bg="#1e1e1e").pack(pady=(10, 2))
    tk.Button(root, text="🔐 Login", font=("Segoe UI", 10), bg="#444", fg="white", width=15,
              activebackground="#666", command=login_page).pack(pady=3)


def login_page():
    clear_window()
    root.configure(bg="#1e1e1e")  # Dark background
    
    # Welcome title
    tk.Label(root, text="Welcome Back! ✨", font=("Segoe Script", 18, "italic"),
             bg="#1e1e1e", fg="#d4af37").pack(pady=(20, 5))
    
    tk.Label(root, text="🔐 Login to your account", font=("Century Gothic", 20, "bold"),
             bg="#1e1e1e", fg="white").pack(pady=(0, 20))
    
    # Entry Form Frame
    form_frame = tk.Frame(root, bg="#1e1e1e")
    form_frame.pack()
    
    # Username Field
    tk.Label(form_frame, text="Username", font=("Segoe UI", 11), bg="#1e1e1e", fg="white").pack(pady=2)
    username_entry = tk.Entry(form_frame, font=("Segoe UI", 11), width=30)
    username_entry.pack(pady=2)
    
    # Password Field
    tk.Label(form_frame, text="Password", font=("Segoe UI", 11), bg="#1e1e1e", fg="white").pack(pady=2)
    password_entry = tk.Entry(form_frame, show="*", font=("Segoe UI", 11), width=30)
    password_entry.pack(pady=2)
    
    # 🔓 Show Password Checkbox
    def toggle_password():
        if show_password.get():
            password_entry.config(show="")
        else:
            password_entry.config(show="*")
    
    show_password = tk.BooleanVar()
    tk.Checkbutton(form_frame, text="Show Password", font=("Segoe UI", 9),
                   variable=show_password, command=toggle_password,
                   bg="#1e1e1e", fg="gray", activebackground="#1e1e1e",
                   selectcolor="#1e1e1e").pack(pady=(0, 10))
    
    # 🔘 Submit Button
    def submit_login():
        global current_user_id
        username = username_entry.get()
        password = password_entry.get()
        
        if not username or not password:
            messagebox.showwarning("Input Error", "Please enter username and password.")
            return
        
        hashed = hash_password(password)
        conn = connect_db()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM users WHERE username=%s AND password=%s", (username, hashed))
        user = cursor.fetchone()
        conn.close()
        
        if user:
            current_user_id = user[0]
            if len(user) > 5 and user[5] == 1:
                messagebox.showinfo("Admin Login", f"Welcome Admin {username}!")
                show_admin_dashboard()
            else:
                messagebox.showinfo("Login Success", f"Welcome {username}!")
                show_user_dashboard()
        else:
            messagebox.showerror("Login Failed", "Invalid username or password.")
    
    # Button Frame
    btn_frame = tk.Frame(root, bg="#1e1e1e")
    btn_frame.pack(pady=10)
    
    tk.Button(btn_frame, text="🔓 Login", font=("Segoe UI", 11, "bold"),
              bg="#333", fg="white", width=20, activebackground="#555",
              command=submit_login).pack(pady=5)
    
    tk.Button(btn_frame, text="🔙 Back", font=("Segoe UI", 11),
              bg="#222", fg="white", width=20, activebackground="#444",
              command=show_landing_page).pack(pady=5)
    
    # Register prompt
    tk.Label(root, text="Don't have an account?", font=("Arial", 10), fg="gray", bg="#1e1e1e").pack(pady=(10, 2))
    tk.Button(root, text="📝 Register", font=("Segoe UI", 10), bg="#444", fg="white", width=15,
              activebackground="#666", command=register_page).pack(pady=3)


def load_products_to_treeview(tree):
    try:
        conn = connect_db()
        cursor = conn.cursor()
        
        tree.delete(*tree.get_children())  # clear old rows
        
        cursor.execute("SELECT brand, type, material, color, stock,  price FROM branded_bags")
        rows = cursor.fetchall()
        
        for row in rows:
            tree.insert("", tk.END, values=row)
        
        conn.close()
    except Exception as e:
        messagebox.showerror("Database Error", f"Failed to load products.\n{e}")


def show_admin_dashboard():
    clear_window()
    apply_theme(root)
    tk.Label(root, text="Admin Dashboard").pack(pady=20)
    tk.Button(root, text="Logout", command=admin_login_page).pack()


def fetch_products(keyword=None):
    conn = connect_db()
    cursor = conn.cursor(pymysql.cursors.DictCursor)
    
    if keyword:
        cursor.execute("SELECT * FROM branded_bags WHERE brand LIKE %s", ('%' + keyword + '%',))
    else:
        cursor.execute("SELECT * FROM branded_bags")
    
    results = cursor.fetchall()
    conn.close()
    return results


def get_dropdown_options():
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("SELECT DISTINCT brand FROM branded_bags")
    brands = [row[0] for row in cursor.fetchall()]
    cursor.execute("SELECT DISTINCT type FROM branded_bags")
    types = [row[0] for row in cursor.fetchall()]
    cursor.execute("SELECT DISTINCT color FROM branded_bags")
    colors = [row[0] for row in cursor.fetchall()]
    cursor.execute("SELECT DISTINCT material FROM branded_bags")
    material = [row[0] for row in cursor.fetchall()]
    conn.close()
    return brands, types, colors, material


def show_user_dashboard():
    clear_window()
    apply_theme(root)
    
    global products_frame, search_entry, category_var, material_var, current_sort
    
    # 🧑 Sticky Top Frame (Search, Filters, Sorting, and Welcome Message)
    sticky_top_frame = tk.Frame(root, bg="#1e1e1e")
    sticky_top_frame.pack(fill="x", pady=(10, 0), padx=10)
    
    tk.Label(
        sticky_top_frame,
        text=f"👜 Luxury Bag Shop (Welcome, {get_current_username()}!)",
        font=("Georgia", 20, "bold"),
        fg="#d4af37",
        bg="#1e1e1e"
    ).pack(pady=(0, 15))
    
    # 🔍 Control Frame
    control_frame = tk.Frame(sticky_top_frame, bg="#1e1e1e")
    control_frame.pack(pady=5)
    
    tk.Label(control_frame, text="🔍 Search:", bg="#1e1e1e", fg="white").grid(row=0, column=0, padx=5)
    search_entry = tk.Entry(control_frame, font=("Segoe UI", 10), width=20)
    search_entry.grid(row=0, column=1, padx=10)
    search_entry.bind("<KeyRelease>", lambda e: refresh_user_products())
    
    # Category Combobox
    tk.Label(control_frame, text="Category:", bg="#1e1e1e", fg="white").grid(row=0, column=2, padx=(20, 10))
    category_var = tk.StringVar(value="All")
    categories = ["All", "Hand Bag", "Sling Bag", "Shoulder Bag", "Backpack", "Tote", "Bucket Bag", "Clutch", "Satchel",
                  "Crossbody", "Chain Bag"]
    category_combo = ttk.Combobox(control_frame, textvariable=category_var, values=categories, state="readonly")
    category_combo.grid(row=0, column=3, padx=5)
    category_combo.bind("<<ComboboxSelected>>", lambda event: refresh_user_products())
    
    # Material Combobox
    tk.Label(control_frame, text="Material:", bg="#1e1e1e", fg="white").grid(row=0, column=4, padx=(20, 10))
    material_var = tk.StringVar(value="All")
    materials = ["All", "Mesh", "Canvas", "Nylon", "Synthetic", "Crystal", "Vegan Leather", "Patent Leather", "Denim",
                 "Patent Vinyl", "Beaded Fabric"]
    material_combo = ttk.Combobox(control_frame, textvariable=material_var, values=materials, state="readonly")
    material_combo.grid(row=0, column=5, padx=5)
    material_combo.bind("<<ComboboxSelected>>", lambda event: refresh_user_products())
    
    # 📊 Sort Buttons
    sort_frame = tk.Frame(sticky_top_frame, bg="#1e1e1e")
    sort_frame.pack(pady=5)
    
    tk.Label(sort_frame, text="📊 Sort by:", bg="#1e1e1e", fg="white").pack(side=tk.LEFT, padx=(10, 5))
    tk.Button(sort_frame, text="⬇ Price", command=lambda: set_user_sort("price_desc")).pack(side=tk.LEFT, padx=5)
    tk.Button(sort_frame, text="⬆ Stock", command=lambda: set_user_sort("stock_asc")).pack(side=tk.LEFT, padx=5)
    tk.Button(sort_frame, text="A-Z", command=lambda: set_user_sort("brand_az")).pack(side=tk.LEFT, padx=5)
    
    # 👜 Centered Product Area
    product_container = tk.Frame(root, bg="#1e1e1e")
    product_container.pack(fill="both", expand=True)
    
    product_area = tk.Frame(product_container, bg="#1e1e1e", width=1000)
    product_area.pack(anchor="center", pady=10)
    
    canvas = tk.Canvas(product_area, bg="#1e1e1e", highlightthickness=0, width=950)
    scrollbar = tk.Scrollbar(product_area, orient="vertical", command=canvas.yview)
    canvas.configure(yscrollcommand=scrollbar.set)
    
    scrollbar.pack(side="right", fill="y")
    canvas.pack(side="left", fill="both", expand=True)
    
    scrollable_frame = tk.Frame(canvas, bg="#1e1e1e")
    canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
    
    def on_frame_configure(event):
        canvas.configure(scrollregion=canvas.bbox("all"))
    
    scrollable_frame.bind("<Configure>", on_frame_configure)
    
    products_frame = scrollable_frame
    
    # 🔄 Load products
    refresh_user_products()
    canvas.update_idletasks()
    canvas.configure(scrollregion=canvas.bbox("all"))
    
    # 🧾 Navigation Buttons
    nav_frame = tk.Frame(root, bg="#1e1e1e")
    nav_frame.pack(pady=10)
    
    tk.Button(nav_frame, text="🛒 View Cart", font=("Segoe UI", 10), width=15,
              bg="#444", fg="white", command=view_cart).pack(side=tk.LEFT, padx=5)
    
    tk.Button(nav_frame, text="🔙 Logout", font=("Segoe UI", 10), width=15,
              bg="#444", fg="#d4af37", command=show_landing_page).pack(side=tk.RIGHT, padx=5)
    
    tk.Button(nav_frame, text="🔙 Back", font=("Segoe UI", 10), width=20,
              bg="#444", fg="white", activebackground="#666", command=show_landing_page).pack(pady=5)


def refresh_filtered_products():
    load_products(
        brand=brand_var.get(),
        type_=type_var.get(),
        color=color_var.get(),
        material=material_var.get()
    
    )


brand_var = tk.StringVar()
type_var = tk.StringVar()
color_var = tk.StringVar()
material_var = tk.StringVar()


def add_to_cart_by_input():
    brand = brand_var.get()
    type_ = type_var.get()
    color = color_var.get()
    material = material_var.get()
    
    if not all([brand, type_, color, material]):
        messagebox.showerror("Error", "Please fill all fields.")
        return
    
    quantity = 1
    
    # You can fetch matching product from DB or existing list
    product = fetch_product_from_db(brand, type_, color, material)
    if not product:
        messagebox.showerror("Error", "Product not found.")
        return
    if quantity > product['quantity']:
        messagebox.showerror("Error", "Not enough stock.")
        return
    
    cart.append({
        'id': product['id'],
        'brand': brand,
        'type': type_,
        'color': color,
        'price': product['price'],
        'material': material,
        'stock': product['quantity'],
        'quantity': quantity
        
    })
    messagebox.showinfo("Cart", f"Added {brand} {type_} x ({material})x{quantity} to cart.")


def refresh_user_products():
    keyword = search_entry.get()
    selected_category = category_var.get()
    selected_sort = current_sort.get()
    selected_material = material_var.get()
    load_products(keyword=keyword, brand="All", type_=selected_category, material=selected_material,
                  sort_by=selected_sort)


def set_user_sort(value):
    current_sort.set(value)
    refresh_user_products()


def get_current_username():
    global current_user_id
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("SELECT username FROM users WHERE id = %s", (current_user_id,))
    result = cursor.fetchone()
    conn.close()
    return result[0] if result else "User"


def add_to_cart(item):
    for cart_item in cart:
        if cart_item['id'] == item['id']:
            if cart_item['quantity'] < item['stock']:
                cart_item['quantity'] += 1
            messagebox.showinfo("Cart", f"Added one more {item['brand']} ({item['material']})!")
            view_cart()
            return
    
    # Not yet in cart
    cart.append({
        'id': item['id'],
        'brand': item['brand'],
        'type': item['type'],
        'color': item['color'],
        'material': item['material'],
        'price': item['price'],
        'quantity': 1,
        'stock': item['stock']
    })
    messagebox.showinfo("Cart", f"Added {item['brand']} ({item['material']}) to cart!")
    view_cart()


def load_products(keyword="", brand="All", type_="All", material="All", sort_by=None):
    for widget in products_frame.winfo_children():
        widget.destroy()
    
    # --- Connect to DB and Query ---
    conn = connect_db()
    cur = conn.cursor()
    
    query = "SELECT id, brand, color, type, material, price, stock FROM branded_bags WHERE 1=1"
    values = []
    
    if keyword:
        query += " AND brand LIKE %s"
        values.append(f"%{keyword}%")
    
    if brand != "All":
        query += " AND brand = %s"
        values.append(brand)
    
    if type_ != "All":
        query += " AND type = %s"
        values.append(type_)
    
    if material != "All":
        query += " AND material = %s"
        values.append(material)
    
    if sort_by == "price_desc":
        query += " ORDER BY price DESC"
    elif sort_by == "stock_asc":
        query += " ORDER BY stock ASC"
    elif sort_by == "brand_az":
        query += " ORDER BY brand ASC"
    
    cur.execute(query, tuple(values))
    products = cur.fetchall()
    conn.close()
    
    # --- Table Headers ---
    headers = ["Brand", "Color", "Material", "Stock", "Price", "Action"]
    for col, header in enumerate(headers):
        tk.Label(products_frame, text=header, font=("Segoe UI", 10, "bold"),
                 fg="white", bg="#2e2e2e", width=15, pady=5,
                 anchor="center", justify="center").grid(row=0, column=col, padx=1, pady=1)
        for col in range(len(headers)):
            products_frame.grid_columnconfigure(col, weight=1)
    
    # --- Product Rows ---
    for i, product in enumerate(products, start=1):
        prod_id, brand, color_str, type_val, material, price, stock = product
        colors = color_str.split(",") if "," in color_str else [color_str]
        color_var = tk.StringVar(value=colors[0])
        
        # Brand
        tk.Label(products_frame, text=brand, bg="#1e1e1e", fg="white", width=15,
                 anchor="center", justify="center").grid(row=i, column=0, padx=20, pady=12)
        
        # Color Dropdown
        color_combo = ttk.Combobox(products_frame, values=colors, state="readonly")  # Use products_frame here
        color_combo.set(colors[0])  # Default selection
        color_combo.grid(row=i, column=1, padx=20, pady=12)
        
        # Material
        tk.Label(products_frame, text=material, bg="#1e1e1e", fg="white", width=15,
                 anchor="center", justify="center").grid(row=i, column=2, padx=20, pady=12)
        
        # Stock with Critical Alert
        stock_fg = "red" if stock <= 5 else "white"
        stock_text = f"⚠️ {stock}" if stock <= 5 else str(stock)
        tk.Label(products_frame, text=stock_text, bg="#1e1e1e", fg=stock_fg, width=15,
                 anchor="center", justify="center").grid(row=i, column=3, padx=20, pady=12)
        
        # Price
        tk.Label(products_frame, text=f"₱{price:,.2f}", bg="#1e1e1e", fg="white", width=15,
                 anchor="center", justify="center").grid(row=i, column=4, padx=20, pady=12)
        
        # Add to Cart Button
        item = {
            'id': prod_id,
            'brand': brand,
            'type': type_val,
            'color': color_var.get(),  # Default color; will update on selection
            'material': material,
            'price': price,
            'stock': stock
        }
        tk.Button(products_frame, text="Add to Cart", bg="#d4af37", fg="black",
                  command=lambda item=item, clr=color_var: add_to_cart({**item, 'color': clr.get()})).grid(row=i,
                                                                                                           column=5,
                                                                                                           padx=5,
                                                                                                           pady=2)


def remove_from_cart(item):
    cart.remove(item)
    
    # Return stock to database
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("UPDATE branded_bags SET stock = stock + %s WHERE id = %s",
                   (item['quantity'], item['id']))
    conn.commit()
    conn.close()
    
    messagebox.showinfo("Removed", "Item removed from cart.")
    view_cart()


def update_stock_after_checkout():
    conn = connect_db()
    cursor = conn.cursor()
    
    for item in cart:
        cursor.execute("UPDATE branded_bags SET stock = stock - %s WHERE id = %s",
                       (item['quantity'], item['id']))
    
    conn.commit()
    conn.close()


def add_to_cart(item):
    if item['stock'] == 0:
        messagebox.showwarning("Out of Stock", f"{item['brand']} ({item['material']}) is out of stock!")
        return
    for cart_item in cart:
        if cart_item['id'] == item['id']:
            if cart_item['quantity'] < item['stock']:
                cart_item['quantity'] += 1
            messagebox.showinfo("Cart", f"Added one more {item['brand']} ({item['material']})!")
            view_cart()
            return
    
    # Not yet in cart
    cart.append({
        'id': item['id'],
        'brand': item['brand'],
        'type': item['type'],
        'color': item['color'],
        'material': item['material'],
        'price': item['price'],
        'quantity': 1,
        'stock': item['stock']
    })
    messagebox.showinfo("Cart", f"Added {item['brand']} ({item['material']}) to cart!")
    view_cart()


def save_order_to_db(transaction_no, date, total, payment_method, payment_type, installment_term):
    conn = connect_db()
    cur = conn.cursor()
    
    try:
        for item in cart:
            cur.execute("""
                INSERT INTO orders (transaction_no, user_id, brand, type, color, material, quantity, price, total, order_date, payment_method, payment_type, installment_term)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
            """, (
                transaction_no, current_user_id, item['brand'], item['type'], item['color'], item['material'],
                item['quantity'], item['price'], total, date, payment_method, payment_type, installment_term
            ))
        conn.commit()
    except Exception as e:
        conn.rollback()
        messagebox.showerror("Error Saving Order", str(e))
    finally:
        conn.close()


def view_cart():
    global confirm_checkout
    from decimal import Decimal
    import tkinter as tk
    from tkinter import messagebox
    from datetime import datetime
    import random
    
    cart_win = tk.Toplevel(root)
    cart_win.title("🛒 Your Cart")
    cart_win.geometry("600x400")
    cart_win.configure(bg="#1e1e1e")
    
    tk.Label(cart_win, text="🛍️ Items in Cart", font=("Century Gothic", 16, "bold"),
             fg="#d4af37", bg="#1e1e1e").pack(pady=10)
    
    if not cart:
        tk.Label(cart_win, text="❌ Your cart is empty.", font=("Arial", 12),
                 fg="white", bg="#1e1e1e").pack(pady=20)
        return
    
    # display cart items
    def refresh_cart_view():
        cart_win.destroy()
        view_cart()
    
    def increase_quantity(item):
        if item['quantity'] < item['stock']:
            item['quantity'] += 1
            refresh_cart_view()
        else:
            messagebox.showwarning(
                "Stock Limit",
                f"Only {item['stock']} left in stock for {item['brand']} {item['type']} ({item['material']}, {item['color']})."
            )
    
    def decrease_quantity(item):
        if item['quantity'] > 1:
            item['quantity'] -= 1
        else:
            cart.remove(item)
            messagebox.showinfo(
                "Removed",
                f"Removed {item['brand']} {item['type']} ({item['material']}, {item['color']}) from cart."
            )
        refresh_cart_view()
    
    for item in cart:
        item_frame = tk.Frame(cart_win, bg="#2a2a2a")
        item_frame.pack(fill=tk.X, pady=5, padx=10)
        
        tk.Label(item_frame,
                 text=f"{item['brand']} {item['type']} {item['material']} ({item['color']}) - ₱{item['price']:,}",
                 font=("Segoe UI", 10), bg="#2a2a2a", fg="white").pack(side=tk.LEFT, padx=5)
        
        qty_frame = tk.Frame(item_frame, bg="#2a2a2a")
        qty_frame.pack(side=tk.LEFT, padx=10)
        
        tk.Button(qty_frame, text="➖", bg="#444", fg="white", width=2,
                  command=lambda i=item: decrease_quantity(i)).pack(side=tk.LEFT)
        
        tk.Label(qty_frame, text=str(item['quantity']), font=("Arial", 10),
                 bg="#2a2a2a", fg="white", width=2).pack(side=tk.LEFT)
        
        tk.Button(qty_frame, text="➕", bg="#444", fg="white", width=2,
                  command=lambda i=item: increase_quantity(i)).pack(side=tk.LEFT)
        
        if item['stock'] <= 5:
            tk.Label(item_frame, text="⚠ Low stock!", fg="orange", bg="#2a2a2a").pack(side=tk.LEFT, padx=10)
        
        tk.Button(item_frame, text="❌", bg="#800", fg="white",
                  command=lambda i=item: (cart.remove(i), refresh_cart_view())).pack(side=tk.RIGHT)
    
    is_discounted = tk.BooleanVar()
    tk.Checkbutton(cart_win, text="🎟️ Apply 20% Senior/PWD Discount", variable=is_discounted,
                   bg="#1e1e1e", fg="white").pack(pady=10)
    
    def checkout():
        cart_win.destroy()
        checkout_win = tk.Toplevel(root)
        checkout_win.title("🧾 Luxury Bag Checkout")
        checkout_win.geometry("600x550")
        checkout_win.configure(bg="#1e1e1e")
        
        tk.Label(
            checkout_win,
            text="🧾 Luxury Bag Checkout",
            font=("Georgia", 16, "bold"),
            bg="#1e1e1e",
            fg="#d4af37"
        ).pack(pady=10)
        
        # Items frame
        items_frame = tk.Frame(checkout_win, bg="#2a2a2a")
        items_frame.pack(padx=20, pady=10, fill=tk.BOTH)
        
        total_price = Decimal("0")
        for item in cart:
            subtotal = Decimal(item['price']) * item['quantity']
            total_price += subtotal
            tk.Label(
                items_frame,
                text=f"{item['brand']} {item['type']} - {item['material']} ({item['color']}) x {item['quantity']} = ₱{int(subtotal):,}",
                bg="#2a2a2a",
                fg="white",
                anchor="w"
            ).pack(anchor="w", padx=10)
            if item['stock'] <= 3:
                tk.Label(
                    items_frame,
                    text=f"⚠ Only {item['stock']} left!",
                    fg="orange",
                    bg="#2a2a2a"
                ).pack(anchor="w", padx=30)
        
        # Payment Method
        tk.Label(checkout_win, text="💳 Payment Method:", fg="white", bg="#1e1e1e").pack(pady=(10, 2))
        payment_method_var = tk.StringVar(value="Cash")
        payment_options = ["Cash", "GCash", "Card"]
        tk.OptionMenu(checkout_win, payment_method_var, *payment_options).pack()
        
        # Installment & payment type
        installment_frame = tk.Frame(checkout_win, bg="#1e1e1e")
        
        payment_type_var = tk.StringVar(value="Full")
        payment_type_frame = tk.Frame(installment_frame, bg="#1e1e1e")
        tk.Label(payment_type_frame, text="Payment Type:", fg="white", bg="#1e1e1e").pack(side=tk.LEFT, padx=5)
        tk.OptionMenu(payment_type_frame, payment_type_var, "Full", "Installment").pack(side=tk.LEFT)
        
        installment_term_var = tk.StringVar(value="3 months")
        term_frame = tk.Frame(installment_frame, bg="#1e1e1e")
        tk.Label(term_frame, text="Term:", fg="white", bg="#1e1e1e").pack(side=tk.LEFT, padx=5)
        tk.OptionMenu(term_frame, installment_term_var, "3 months", "6 months", "12 months").pack(side=tk.LEFT)
        
        monthly_payment_var = tk.StringVar()
        monthly_payment_label = tk.Label(
            checkout_win,
            textvariable=monthly_payment_var,
            fg="white",
            bg="#1e1e1e",
            font=("Arial", 11, "italic")
        )
        
        # Discount
        is_discounted = tk.BooleanVar()
        tk.Checkbutton(
            checkout_win,
            text="🎟️ Apply 20% Senior/PWD Discount",
            variable=is_discounted,
            fg="white",
            bg="#1e1e1e"
        ).pack(pady=10)
        
        final_price_var = tk.StringVar(value=f"₱{int(total_price):,}")
        tk.Label(checkout_win, text="Final Price:", fg="white", bg="#1e1e1e").pack()
        tk.Label(
            checkout_win,
            textvariable=final_price_var,
            font=("Arial", 14, "bold"),
            fg="#00ffcc",
            bg="#1e1e1e"
        ).pack()
        
        change_var = tk.StringVar()
        tk.Label(checkout_win, text="💵 Cash Given:", fg="white", bg="#1e1e1e").pack(pady=5)
        cash_entry = tk.Entry(checkout_win)
        cash_entry.pack()
        tk.Label(checkout_win, text="🔁 Change:", fg="white", bg="#1e1e1e").pack()
        tk.Label(
            checkout_win,
            textvariable=change_var,
            font=("Arial", 12, "bold"),
            fg="#d4af37",
            bg="#1e1e1e"
        ).pack()
        
        # PIN for GCash
        pin_entry_frame = tk.Frame(checkout_win, bg="#1e1e1e")
        pin_notice = tk.Label(pin_entry_frame, text="🔒 Need to enter PIN before confirming.", fg="orange",
                              bg="#1e1e1e")
        tk.Label(pin_entry_frame, text="Enter PIN/Code:", fg="white", bg="#1e1e1e").pack(side=tk.LEFT, padx=5)
        pin_entry = tk.Entry(pin_entry_frame, show="*")
        pin_entry.pack(side=tk.LEFT)
        
        confirm_button = tk.Button(
            checkout_win,
            text="💳 Confirm",
            bg="#0a0",
            fg="white",
            width=15,
            command=lambda: confirm_checkout(
                payment_method_var.get(),
                cash_entry,
                final_price_var,
                pin_entry,
                checkout_win,
                cart_win,
                payment_type_var.get(),
                installment_term_var.get(),
                is_discounted.get()
            )
        )
        confirm_button.pack(pady=10)
        
        # Cancel button
        tk.Button(
            checkout_win,
            text="❌ Cancel",
            bg="#800",
            fg="white",
            width=15,
            command=checkout_win.destroy
        ).pack()
        
        # update final price
        def update_final_price(*args):
            price = total_price * Decimal("0.80") if is_discounted.get() else total_price
            final_price_var.set(f"₱{int(price):,}")
            update_change()
        
        def update_change(*args):
            try:
                final = Decimal(final_price_var.get().replace("₱", "").replace(",", ""))
                cash = Decimal(cash_entry.get())
                if payment_method_var.get() == "Card" and payment_type_var.get() == "Installment":
                    # allow partial for installment
                    change_var.set(f"Partial: ₱{int(cash):,}")
                else:
                    change_var.set(f"₱{int(cash - final):,}" if cash >= final else "Insufficient")
            except:
                change_var.set("")
        
        def update_monthly_payment():
            if payment_method_var.get() == "Card" and payment_type_var.get() == "Installment":
                try:
                    months = int(installment_term_var.get().split()[0])
                    monthly = (total_price * Decimal("0.8")) / months if is_discounted.get() else total_price / months
                    monthly_payment_var.set(f"💰 Monthly Payment: ₱{int(monthly):,} x {months} months")
                    monthly_payment_label.pack()
                except:
                    monthly_payment_var.set("")
                    monthly_payment_label.pack_forget()
            else:
                monthly_payment_label.pack_forget()
        
        # update UI on payment method change
        def update_payment_ui(*args):
            method = payment_method_var.get()
            if method == "Card":
                installment_frame.pack(pady=5)
                payment_type_frame.pack(pady=3)
                if payment_type_var.get() == "Installment":
                    term_frame.pack(pady=3)
                    update_monthly_payment()  # Update monthly payment here
                else:
                    term_frame.pack_forget()
                    monthly_payment_label.pack_forget()
            else:
                installment_frame.pack_forget()
                payment_type_frame.pack_forget()
                term_frame.pack_forget()
                monthly_payment_label.pack_forget()
            toggle_pin()
        
        # Ensure the term dropdown also triggers the monthly payment update
        installment_term_var.trace_add("write", lambda *args: update_monthly_payment())
        
        def toggle_pin(*args):
            if payment_method_var.get() == "GCash":
                pin_entry_frame.pack(pady=5)
                pin_notice.pack()
                confirm_button.config(state=tk.DISABLED if not pin_entry.get() else tk.NORMAL)
            else:
                pin_entry_frame.pack_forget()
                pin_notice.pack_forget()
                confirm_button.config(state=tk.NORMAL)
        
        def pin_change(event):
            if payment_method_var.get() == "GCash":
                confirm_button.config(state=tk.NORMAL if pin_entry.get() else tk.DISABLED)
        
        is_discounted.trace_add("write", update_final_price)
        cash_entry.bind("<KeyRelease>", update_change)
        payment_method_var.trace_add("write", update_payment_ui)
        payment_type_var.trace_add("write", update_payment_ui)
        pin_entry.bind("<KeyRelease>", pin_change)
        
        update_final_price()
    
    def confirm_checkout(payment_method, cash_entry, final_price_var, pin_entry, checkout_win, cart_win, payment_type,
                         installment_term, is_discounted):
        try:
            final = Decimal(final_price_var.get().replace("₱", "").replace(",", ""))
            cash = Decimal(cash_entry.get())
            if payment_type == "Full" and cash < final:
                messagebox.showerror("Error", "Insufficient cash.")
                return
            
            if payment_type == "Installment" and cash <= 0:
                messagebox.showwarning("REMINDER‼", "Installment selected. Partial payment accepted.")
            
            if payment_method == "Gcash" and not pin_entry.get():
                messagebox.showerror("Error", "Please enter your PIN/Code.")
                return
        except:
            messagebox.showerror("Error", "Invalid cash input.")
            return
        
        now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        transaction_no = "TXN" + str(random.randint(10000, 99999))
        save_order_to_db(transaction_no, now, final, payment_method, payment_type, installment_term)
        # assuming you have these helper functions
        save_order_to_db(transaction_no, now, final, payment_method, payment_type, installment_term)
        update_stock_after_checkout()
        receipt_text = generate_receipt(transaction_no, now, final, cash, payment_method, is_discounted, payment_type,
                                        installment_term)
        
        cart.clear()
        checkout_win.destroy()
        cart_win.destroy()
        load_products()
        show_receipt(receipt_text)
        messagebox.showinfo("Success", f"Transaction complete!\nChange: ₱{int(cash - final):,}")
    
    tk.Button(cart_win, text="✅ Proceed to Checkout", bg="#0a0", fg="white",
              font=("Arial", 11, "bold"), command=checkout).pack(pady=10)


def cancel_checkout(checkout_win, cart_win):
    # Return all cart items' stock
    conn = connect_db()
    cursor = conn.cursor()
    for item in cart:
        cursor.execute("UPDATE branded_bags SET stock = stock + %s WHERE id = %s",
                       (item['quantity'], item['id']))
    conn.commit()
    conn.close()
    
    messagebox.showinfo("Cancelled", "Checkout cancelled. Stock returned.")
    checkout_win.destroy()
    cart_win.destroy()
    load_products()


def generate_receipt(transaction_no, now, final, cash, payment_method, is_discounted, payment_type="Full",
                     installment_term="N/A"):
    receipt = f"""
👜 Luxury Bag Shop Receipt
------------------------------
Transaction No: {transaction_no}
Date: {now}

Payment Method: {payment_method}
Total Amount: ₱{int(final):,}
"""
    
    if is_discounted:
        receipt += "(20% Senior/PWD Discount Applied)\n"
    
    if payment_method == "Card" and payment_type == "Installment":
        try:
            months = int(installment_term.split()[0])
            monthly = int(final / months)
            receipt += f"""
------------------------------
Installment Plan:
Term: {installment_term}
Monthly Payment: ₱{monthly:,}
Downpayment Paid Today: ₱{int(cash):,}
Remaining Balance: ₱{int(final - cash):,}
"""
        except:
            receipt += "\n(Installment details unavailable)\n"
    else:
        receipt += f"Cash Tendered: ₱{int(cash):,}\nChange: ₱{int(cash - final):,}\n"
    
    receipt += "\n✅ Thank you for shopping with us!"
    return receipt


def show_receipt(receipt_text):
    receipt_win = tk.Toplevel(root)
    receipt_win.title("🧾 Receipt")
    receipt_win.geometry("400x500")
    receipt_win.configure(bg="white")
    
    tk.Label(receipt_win, text="🧾 Official Receipt", font=("Arial", 14, "bold"), fg="black", bg="white").pack(pady=10)
    receipt_box = tk.Text(receipt_win, font=("Courier New", 10), bg="white", fg="black", wrap=tk.WORD)
    receipt_box.insert(tk.END, receipt_text)
    receipt_box.config(state=tk.DISABLED)
    receipt_box.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)
    
    tk.Button(receipt_win, text="Close", command=receipt_win.destroy).pack(pady=10)


def remove_from_cart(item):
    cart.remove(item)
    
    # Return stock to database
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("UPDATE branded_bags SET stock = stock + %s WHERE id = %s",
                   (item['quantity'], item['id']))
    conn.commit()
    conn.close()
    
    messagebox.showinfo("Removed", "Item removed from cart.")
    view_cart()


# Function for searching products by brand
def search_products(keyword):
    clear_window()
    global products
    tk.Label(root, text=f"🔎 Search Results for '{keyword}'", font=("Arial", 14, "bold")).pack(pady=10)
    
    results_frame = tk.Frame(root)
    results_frame.pack()
    
    conn = connect_db()
    cur = conn.cursor()
    cur.execute("SELECT id, brand, material, price, stock FROM branded_bags WHERE brand LIKE %s", (f"%{keyword}%",))
    results = cur.fetchall()
    conn.close()
    
    if results:
        tk.Label(results_frame, text=f"{'P_ID':<5}{'Brand':<15}{'Material':<12}{'Price':<10}{'Stock':<5}",
                 font=("Courier", 12, "bold")).pack()
        tk.Label(results_frame, text="=" * 60, font=("Courier", 10)).pack()
        for prod in results:
            pid, brand, material, price, stock = prod
            row = f"{pid:<5}{brand:<15}{material:<12}₱{price:<8}{stock:<5}"
            tk.Label(results_frame, text=row, font=("Courier", 11)).pack()
    else:
        tk.Label(results_frame, text="❌ No products found.", font=("Arial", 12)).pack()
    
    tk.Button(root, text="🔙 Back to Dashboard", command=show_user_dashboard).pack(pady=10)


# === Global Filter Variables ===
search_entry = None
category_var = tk.StringVar(value="All")
current_sort = tk.StringVar(value="")  # Use empty string instead of None


def refresh_products():
    keyword = search_entry.get()
    selected_category = category_var.get()
    selected_material = material_var.get()
    selected_sort = current_sort.get()
    load_admin_products(keyword=keyword, category=selected_category, material=selected_material, sort_by=selected_sort)


def set_sort(value):
    current_sort.set(value)
    refresh_products()


def show_admin_dashboard():
    global search_entry, category_var, current_sort, admin_products_frame
    
    clear_window()
    root.configure(bg="#1e1e1e")
    
    topbar_frame = tk.Frame(root, bg="#1e1e1e")
    topbar_frame.pack(fill="x", padx=20, pady=(10, 0))
    
    global admin_products_frame
    global material_var
    
    # Title
    tk.Label(topbar_frame, text="👜 Luxury Bag Shop Admin Dashboard",
             font=("Century Gothic", 18, "bold"),
             bg="#1e1e1e", fg="#d4af37").pack(side=tk.LEFT)
    
    # Logout Button
    tk.Button(topbar_frame, text="🔓 Logout", font=("Segoe UI", 10),
              bg="#800", fg="white", command=admin_login_page).pack(side=tk.RIGHT)
    
    # === Controls Section ===
    control_frame = tk.Frame(root, bg="#1e1e1e")
    control_frame.pack(pady=10, fill=tk.X, padx=20)
    
    # Search Entry
    tk.Label(control_frame, text="🔍 Search:", bg="#1e1e1e", fg="white").pack(side=tk.LEFT)
    search_entry = tk.Entry(control_frame)
    search_entry.pack(side=tk.LEFT, padx=5)
    
    # Category Dropdown
    tk.Label(control_frame, text="🔽 Category:", bg="#1e1e1e", fg="white").pack(side=tk.LEFT, padx=(15, 0))
    categories = ["All", "Hand Bag", "Sling Bag", "Shoulder Bag", "Backpack", "Tote", "Bucket Bag", "Clutch", "Satchel",
                  "Crossbody", "Chain Bag"]
    tk.OptionMenu(control_frame, category_var, *categories).pack(side=tk.LEFT)
    
    # Material Dropdown
    tk.Label(control_frame, text="🧵 Material:", bg="#1e1e1e", fg="white").pack(side=tk.LEFT, padx=(15, 0))
    material_var = tk.StringVar(value="All")
    materials = ["All", "Mesh", "Canvas", "Nylon", "Synthetic", "Crystal", "Vegan Leather", "Patent Leather", "Denim",
                 "Patent Vinyl", "Beaded Fabric"]  # customize based on your database
    tk.OptionMenu(control_frame, material_var, *materials).pack(side=tk.LEFT)
    
    # Sort Buttons Frame
    sort_frame = tk.Frame(root, bg="#1e1e1e")
    sort_frame.pack(pady=5)
    
    # 🧾 Navigation Buttons
    nav_frame = tk.Frame(root, bg="#1e1e1e")
    nav_frame.pack(pady=10)
    
    tk.Label(sort_frame, text="📊 Sort by:", bg="#1e1e1e", fg="white").pack(side=tk.LEFT, padx=(10, 5))
    tk.Button(sort_frame, text="⬇ Price", command=lambda: set_sort("price_desc")).pack(side=tk.LEFT, padx=2)
    tk.Button(sort_frame, text="⬆ Stock", command=lambda: set_sort("stock_asc")).pack(side=tk.LEFT, padx=2)
    tk.Button(sort_frame, text="A-Z", command=lambda: set_sort("brand_az")).pack(side=tk.LEFT, padx=2)
    
    product_area = tk.Frame(root, bg="#1e1e1e")
    product_area.pack(fill="both", expand=True, padx=50)
    
    canvas = tk.Canvas(product_area, bg="#1e1e1e", highlightthickness=0)
    scrollbar = tk.Scrollbar(product_area, orient="vertical", command=canvas.yview)
    canvas.configure(yscrollcommand=scrollbar.set)
    
    scrollbar.pack(side="right", fill="y")
    canvas.pack(side="left", fill="both", expand=True)
    
    # Inside scrollable canvas
    scrollable_frame = tk.Frame(canvas, bg="#1e1e1e")
    canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
    
    # Bind to update scroll region
    scrollable_frame.bind(
        "<Configure>",
        lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
    )
    
    # Assign as container for product cards
    admin_products_frame = scrollable_frame
    
    # Load products initially
    load_admin_products()
    
    # Bottom Buttons
    bottom_frame = tk.Frame(root, bg="#1e1e1e")
    bottom_frame.pack(pady=10)
    
    tk.Button(bottom_frame, text="➕ Add New Bag", bg="#333", fg="white", width=18,
              command=add_new_bag_form).pack(side=tk.LEFT, padx=10)
    
    tk.Button(bottom_frame, text="📁 Generate Sales Report", bg="#555", fg="white", width=22,
              command=generate_sales_report).pack(side=tk.LEFT, padx=10)
    
    tk.Button(bottom_frame, text="🧾 View Order History", bg="#444", fg="white",
              width=20, command=view_order_history).pack(side=tk.LEFT, padx=10)
    
    tk.Button(bottom_frame, text="🔙 Back", bg="#444", fg="white",
              font=("Segoe UI", 10), width=20,
              activebackground="#666", command=show_mode_selection).pack(pady=5)
    
    # Event Bindings for Real-Time Filtering
    search_entry.bind("<KeyRelease>", lambda e: refresh_products())
    category_var.trace_add("write", lambda *args: refresh_products())
    material_var.trace_add("write", lambda *args: refresh_products())


def load_admin_products(keyword=None, search_term=None, category=None, material=None, sort_by=None):
    for widget in admin_products_frame.winfo_children():
        widget.destroy()
    
    conn = connect_db()
    cursor = conn.cursor(pymysql.cursors.DictCursor)
    
    query = "SELECT * FROM branded_bags WHERE 1"
    params = []
    
    if not search_term and keyword:
        search_term = keyword
    
    if search_term:
        query += " AND brand LIKE %s"
        params.append(f"%{search_term}%")
    
    if category and category != "All":
        query += " AND type = %s"
        params.append(category)
    
    if material and material != "All":
        query += " AND material = %s"
        params.append(material)
    
    if sort_by == "price_desc":
        query += " ORDER BY price DESC"
    elif sort_by == "stock_asc":
        query += " ORDER BY stock ASC"
    elif sort_by == "brand_az":
        query += " ORDER BY brand ASC"
    
    cursor.execute(query, params)
    results = cursor.fetchall()
    conn.close()
    
    max_columns = 5
    row = 0
    col = 0  # We only care about column, all cards go in one row
    
    for item in results:
        card = tk.Frame(admin_products_frame, bg="#2a2a2a", bd=2, relief="raised", padx=10, pady=10)
        card.grid(row=row, column=col, padx=15, pady=15, sticky="n")
        
        # Card contents
        tk.Label(card, text=f"👜 {item['type']}", font=("Arial", 12, "bold"), fg="#d4af37", bg="#2a2a2a").pack(
            anchor="w")
        tk.Label(card, text=f"Brand: {item['brand']}", fg="white", bg="#2a2a2a").pack(anchor="w")
        tk.Label(card, text=f"Color: {item['color']}", fg="white", bg="#2a2a2a").pack(anchor="w")
        tk.Label(card, text=f"Material: {item['material']}", fg="white", bg="#2a2a2a").pack(anchor="w")
        
        # Determine stock color based on thresholds
        if item['stock'] >= 430:
            stock_color = "red"  # Overstock
        elif item['stock'] >= 350:
            stock_color = "blue"  # High stock
        elif item['stock'] >= 250:
            stock_color = "green"  # Normal range
        elif item['stock'] <= 15:
            stock_color = "orange"  # Low stock
        else:
            stock_color = "white"
        
        # Status message below stock count
        if item['stock'] >= 430:
            tk.Label(card, text="🔴 Overstock Alert!",
                     fg="red", bg="#2a2a2a", font=("Arial", 9, "italic")).pack(anchor="w")
        elif item['stock'] >= 350:
            tk.Label(card, text="🔵 High stock level.",
                     fg="blue", bg="#2a2a2a", font=("Arial", 9, "italic")).pack(anchor="w")
        elif item['stock'] >= 250:
            tk.Label(card, text="✅ Stock is within optimal range.",
                     fg="green", bg="#2a2a2a", font=("Arial", 9, "italic")).pack(anchor="w")
        elif item['stock'] <= 15:
            tk.Label(card, text="⚠ Low stock!",
                     fg="orange", bg="#2a2a2a", font=("Arial", 9, "italic")).pack(anchor="w")
        
        tk.Label(card, text=f"Stock: {item['stock']}", fg=stock_color, bg="#2a2a2a",
                 font=("Segoe UI", 10, "bold")).pack(anchor="w")
        
        tk.Label(card, text=f"Price: ₱{item['price']:,}", fg="white", bg="#2a2a2a").pack(anchor="w")
        
        btn_frame = tk.Frame(card, bg="#2a2a2a")
        btn_frame.pack(anchor="center", pady=5)
        
        tk.Button(btn_frame, text="✏ Edit", bg="#444", fg="white", width=8,
                  command=lambda i=item: edit_bag_form(i)).pack(side=tk.LEFT, padx=3)
        tk.Button(btn_frame, text="🗑 Delete", bg="#800", fg="white", width=8,
                  command=lambda i=item: delete_bag(i)).pack(side=tk.LEFT, padx=3)
        
        col += 1
        if col >= max_columns:
            col = 0
            row += 1


def delete_bag(item):
    confirm = messagebox.askyesno("Confirm Delete", f"Are you sure you want to delete {item['brand']} {item['type']}?")
    if not confirm:
        return
    
    conn = connect_db()
    cursor = conn.cursor()
    try:
        cursor.execute("DELETE FROM branded_bags WHERE id = %s", (item['id'],))
        conn.commit()
        messagebox.showinfo("Success", "Bag deleted successfully.")
        load_admin_products()  # reload product list
    except Exception as e:
        conn.rollback()
        messagebox.showerror("Error", f"Failed to delete bag: {e}")
    finally:
        conn.close()


def edit_bag_form(bag):
    edit_win = tk.Toplevel(root)
    edit_win.title("✏ Edit Bag")
    edit_win.geometry("400x450")
    edit_win.configure(bg="#1e1e1e")
    
    tk.Label(edit_win, text="✏ Edit Bag Details", font=("Segoe UI", 14, "bold"),
             bg="#1e1e1e", fg="#d4af37").pack(pady=10)
    
    # Define dropdown options
    brand_options = ["Louis Vuitton", "Gucci", "Chanel", "Prada", "Hermès"]
    type_options = ["Hand Bag", "Sling Bag", "Shoulder Bag", "Backpack", "Tote", "Bucket Bag", "Clutch", "Satchel",
                    "Crossbody", "Chain Bag"]
    color_options = ["Black", "Metallic Rose", "Gold", "White", "Beige", "Emerald", "Blush Pink", "Navy Blue",
                     "Mint Green", "Powder Blue"]
    material_options = ["Mesh", "Canvas", "Nylon", "Synthetic", "Crystal", "Vegan Leather", "Patent Leather", "Denim",
                        "Patent Vinyl", "Beaded Fabric"]
    
    fields = {}
    
    def add_dropdown(label_text, key, options):
        tk.Label(edit_win, text=label_text, bg="#1e1e1e", fg="white").pack()
        combo = ttk.Combobox(edit_win, values=options, state="readonly")
        combo.set(bag[key])
        combo.pack(pady=5)
        fields[key] = combo
    
    def add_entry(label_text, key):
        tk.Label(edit_win, text=label_text, bg="#1e1e1e", fg="white").pack()
        entry = tk.Entry(edit_win)
        entry.insert(0, str(bag[key]))
        entry.pack(pady=10)
        fields[key] = entry
    
    # Dropdown fields
    add_dropdown("Brand", "brand", brand_options)
    add_dropdown("Type", "type", type_options)
    add_dropdown("Color", "color", color_options)
    add_dropdown("Material", "material", material_options)
    
    # Entry fields
    add_entry("Price (₱)", "price")
    add_entry("Stock", "stock")
    
    def save_changes():
        try:
            brand = fields["brand"].get().strip()
            type_ = fields["type"].get().strip()
            color = fields["color"].get().strip()
            material = fields["material"].get().strip()
            price = Decimal(fields["price"].get().strip())
            stock = int(fields["stock"].get().strip())
            
            if not brand or not type_ or not color or not material:
                messagebox.showwarning("Missing Info", "Please fill in all fields.")
                return
            
            # 🚫 Max stock limit check
            if stock >= 500:
                messagebox.showwarning("⚠ Stock Limit Reached", "Stock cannot exceed 499 items.")
                return
            
            # ⚠ Low stock warning (allowed, but alert the admin)
            if stock <= 10:
                messagebox.showinfo("🔔 Low Stock Warning", f"The entered stock is very low ({stock} items).")
            
            # ✅ Update the database
            conn = connect_db()
            cursor = conn.cursor()
            cursor.execute("""
                UPDATE branded_bags
                SET brand=%s, type=%s, color=%s, material=%s, price=%s, stock=%s
                WHERE id=%s
            """, (brand, type_, color, material, price, stock, bag['id']))
            conn.commit()
            conn.close()
            
            messagebox.showinfo("✅ Success", "Bag updated successfully!")
            edit_win.destroy()
            refresh_products()
        
        except ValueError:
            messagebox.showerror("Input Error", "Invalid price or stock value.")
        except Exception as e:
            messagebox.showerror("Database Error", str(e))
    
    btn_frame = tk.Frame(edit_win, bg="#1e1e1e")
    btn_frame.pack(pady=15)
    
    tk.Button(btn_frame, text="💾 Save", bg="#0a0", fg="white", width=10,
              command=save_changes).pack(side=tk.LEFT, padx=10)
    
    tk.Button(btn_frame, text="❌ Cancel", bg="#800", fg="white", width=10,
              command=edit_win.destroy).pack(side=tk.LEFT, padx=10)


def add_new_bag_form():
    add_win = tk.Toplevel(root)
    add_win.title("➕ Add New Bag")
    add_win.geometry("350x430")
    add_win.configure(bg="#1e1e1e")
    
    tk.Label(add_win, text="Add New Bag", font=("Segoe UI", 14, "bold"),
             bg="#1e1e1e", fg="#d4af37").pack(pady=10)
    
    entries = {}
    
    # Dropdown options
    type_options = ["Hand Bag", "Sling Bag", "Shoulder Bag", "Backpack", "Tote", "Bucket Bag", "Clutch", "Satchel",
                    "Crossbody", "Chain Bag"]
    color_options = ["Black", "Metallic Rose", "Gold", "White", "Beige", "Emerald", "Blush Pink", "Navy Blue",
                     "Mint Green", "Powder Blue"]
    material_options = ["Mesh", "Canvas", "Nylon", "Synthetic", "Crystal", "Vegan Leather", "Patent Leather", "Denim",
                        "Patent Vinyl", "Beaded Fabric"]
    
    def add_label_input(label, widget):
        tk.Label(add_win, text=label, bg="#1e1e1e", fg="white").pack()
        widget.pack(pady=5)
    
    # Brand Entry
    brand_entry = tk.Entry(add_win)
    add_label_input("Brand:", brand_entry)
    entries["brand"] = brand_entry
    
    # Type Dropdown
    type_combo = ttk.Combobox(add_win, values=type_options, state="readonly")
    type_combo.set(type_options[0])
    add_label_input("Type:", type_combo)
    entries["type"] = type_combo
    
    # Color Dropdown
    color_combo = ttk.Combobox(add_win, values=color_options, state="readonly")
    color_combo.set(color_options[0])
    add_label_input("Color:", color_combo)
    entries["color"] = color_combo
    
    # Material Dropdown
    material_combo = ttk.Combobox(add_win, values=material_options, state="readonly")
    material_combo.set(material_options[0])
    add_label_input("Material:", material_combo)
    entries["material"] = material_combo
    
    # Price Entry
    price_entry = tk.Entry(add_win)
    add_label_input("Price (₱):", price_entry)
    entries["price"] = price_entry
    
    # Stock Entry
    stock_entry = tk.Entry(add_win)
    add_label_input("Stock:", stock_entry)
    entries["stock"] = stock_entry
    
    # Save to Database
    def add_to_db():
        try:
            data = {k: v.get().strip() for k, v in entries.items()}
            if not all(data.values()):
                messagebox.showwarning("Missing Info", "Please fill in all fields.")
                return
            
            # Convert and validate
            price = int(data['price'])
            stock = int(data['stock'])
            
            # 🚫 Max stock check
            if stock >= 500:
                messagebox.showwarning("⚠ Stock Limit Reached", "Stock cannot exceed 499 items.")
                return
            
            # ⚠ Low stock warning (but allow insert)
            if stock <= 10:
                messagebox.showinfo("🔔 Low Stock Warning", f"Low stock value entered: {stock}")
            
            # ✅ Insert into database
            conn = connect_db()
            cur = conn.cursor()
            cur.execute("""
                INSERT INTO branded_bags (brand, type, color, material, price, stock)
                VALUES (%s, %s, %s, %s, %s, %s)
            """, (
                data['brand'], data['type'], data['color'],
                data['material'], price, stock
            ))
            conn.commit()
            conn.close()
            
            messagebox.showinfo("Success", "New bag added successfully!")
            add_win.destroy()
            load_admin_products()  # Refresh product list
        
        except ValueError:
            messagebox.showerror("Input Error", "Price and Stock must be numeric.")
        except Exception as e:
            messagebox.showerror("Database Error", str(e))
    
    # Save Button
    tk.Button(add_win, text="✅ Save", bg="#0a0", fg="white", font=("Segoe UI", 10, "bold"),
              width=15, command=add_to_db).pack(pady=15)


def view_order_history():
    history_win = tk.Toplevel(root)
    history_win.title("🧾 Order History")
    history_win.geometry("800x500")
    history_win.configure(bg="#1e1e1e")
    
    tk.Label(history_win, text="Order History", font=("Segoe UI", 16, "bold"),
             bg="#1e1e1e", fg="#d4af37").pack(pady=10)
    
    frame = tk.Frame(history_win, bg="#2a2a2a")
    frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
    
    conn = connect_db()
    cur = conn.cursor(pymysql.cursors.DictCursor)
    cur.execute("SELECT * FROM orders ORDER BY order_date DESC")
    orders = cur.fetchall()
    conn.close()
    
    for order in orders:
        summary = (f"TXN: {order['transaction_no']} | "
                   f"{order['brand']} {order['type']} [{order['material']} ({order['color']}) x {order['quantity']} | "
                   f"₱{order['price']:,} | Total: ₱{order['total']:,} | "
                   f"{order['payment_method']} | Date: {order['order_date']}")
        tk.Label(frame, text=summary, bg="#2a2a2a", fg="white", anchor="w", justify="left",
                 wraplength=750).pack(anchor="w", pady=2)


import csv
from tkinter import filedialog


def generate_sales_report():
    conn = connect_db()
    cursor = conn.cursor(pymysql.cursors.DictCursor)
    cursor.execute("SELECT * FROM orders ORDER BY order_date DESC")
    orders = cursor.fetchall()
    conn.close()
    
    if not orders:
        messagebox.showinfo("No Data", "No orders found to generate report.")
        return
    
    # Let admin choose save location
    file_path = filedialog.asksaveasfilename(defaultextension=".csv",
                                             filetypes=[("CSV Files", "*.csv")],
                                             title="Save Sales Report As")
    if not file_path:
        return
    
    try:
        with open(file_path, mode='w', newline='', encoding='utf-8') as file:
            writer = csv.writer(file)
            writer.writerow(["Transaction No", "User ID", "Brand", "Type", "Material", "Color", "Qty", "Price",
                             "Total", "Order Date", "Payment Method"])
            for order in orders:
                writer.writerow([
                    order['transaction_no'], order['user_id'], order['brand'], order['type'], order['material'],
                    order['color'], order['quantity'], order['price'],
                    order['total'], order['order_date'], order['payment_method']
                ])
        messagebox.showinfo("Success", "Sales report saved successfully.")
    except Exception as e:
        messagebox.showerror("Error", f"Failed to save report:\n{e}")


show_splash_screen()
root.mainloop()