
import tkinter as tk
from tkinter import ttk, messagebox
from db_connection import create_connection
from appointments import open_booking, open_my_appointments
import hashlib


# =====================================
# PASSWORD HASHING
# =====================================

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()


# =====================================
# PATIENT LOGIN
# =====================================

def login_patient(email, password, window):

    if not email or not password:
        messagebox.showerror("Error", "Enter email and password.")
        return

    connection = create_connection()

    if connection is None:
        messagebox.showerror("Error", "Database connection failed.")
        return

    cursor = connection.cursor(dictionary=True)

    try:
        query = """
        SELECT * FROM users
        WHERE email = %s
        AND password_hash = %s
        AND role = 'patient'
        """

        cursor.execute(query, (email, hash_password(password)))
        patient = cursor.fetchone()

        if patient:
            messagebox.showinfo(
                "Success",
                "Welcome, " + patient["full_name"] + "!"
            )

            window.destroy()
            open_patient_dashboard(patient)

        else:
            messagebox.showerror(
                "Login Failed",
                "Invalid email or password."
            )

    except Exception as e:
        messagebox.showerror("Error", str(e))

    finally:
        cursor.close()
        connection.close()


def open_login():

    window = tk.Toplevel()
    window.title("Patient Login")
    window.geometry("450x350")
    window.configure(bg="white")

    tk.Label(
        window,
        text="Patient Login",
        font=("Arial", 22, "bold"),
        bg="white",
        fg="#173B57"
    ).pack(pady=30)

    tk.Label(window, text="Email", bg="white").pack()

    email_entry = tk.Entry(window, width=35)
    email_entry.pack(pady=8)

    tk.Label(window, text="Password", bg="white").pack()

    password_entry = tk.Entry(window, width=35, show="*")
    password_entry.pack(pady=8)

    tk.Button(
        window,
        text="Login",
        bg="#173B57",
        fg="white",
        font=("Arial", 12, "bold"),
        command=lambda: login_patient(
            email_entry.get().strip(),
            password_entry.get(),
            window
        )
    ).pack(pady=25)


# =====================================
# PATIENT DASHBOARD
# =====================================

def open_patient_dashboard(patient):

    dashboard = tk.Toplevel()
    dashboard.title("Patient Dashboard")
    dashboard.geometry("800x550")
    dashboard.configure(bg="#F4F7FA")

    tk.Label(
        dashboard,
        text="Welcome, " + patient["full_name"],
        font=("Arial", 22, "bold"),
        bg="#F4F7FA",
        fg="#173B57"
    ).pack(pady=40)

    tk.Label(
        dashboard,
        text="Patient Dashboard",
        font=("Arial", 16),
        bg="#F4F7FA"
    ).pack()

    tk.Button(
        dashboard,
        text="Book Appointment",
        bg="#173B57",
        fg="white",
        font=("Arial", 12, "bold"),
        width=25,
        command=lambda: open_booking(patient)
    ).pack(pady=25)

    tk.Button(
        dashboard,
        text="My Appointments",
        bg="#287A63",
        fg="white",
        font=("Arial", 12, "bold"),
        width=25,
        command=lambda: open_my_appointments(patient)
    ).pack(pady=15)


# =====================================
# ADMIN LOGIN
# =====================================

def login_admin(email, password, window):

    if not email or not password:
        messagebox.showerror("Error", "Enter email and password.")
        return

    connection = create_connection()

    if connection is None:
        messagebox.showerror("Error", "Database connection failed.")
        return

    cursor = connection.cursor(dictionary=True)

    try:
        query = """
        SELECT * FROM users
        WHERE email = %s
        AND password_hash = %s
        AND role = 'admin'
        """

        cursor.execute(query, (email, hash_password(password)))
        admin = cursor.fetchone()

        if admin:
            messagebox.showinfo(
                "Success",
                "Admin Login Successful!"
            )

            window.destroy()
            open_admin_dashboard(admin)

        else:
            messagebox.showerror(
                "Login Failed",
                "Invalid admin email or password."
            )

    except Exception as e:
        messagebox.showerror("Error", str(e))

    finally:
        cursor.close()
        connection.close()


def open_admin_login():

    window = tk.Toplevel()
    window.title("Admin Login")
    window.geometry("450x350")
    window.configure(bg="white")

    tk.Label(
        window,
        text="ADMIN LOGIN",
        font=("Arial", 22, "bold"),
        bg="white",
        fg="#173B57"
    ).pack(pady=30)

    tk.Label(window, text="Email", bg="white").pack()

    email_entry = tk.Entry(window, width=35)
    email_entry.pack(pady=8)

    tk.Label(window, text="Password", bg="white").pack()

    password_entry = tk.Entry(window, width=35, show="*")
    password_entry.pack(pady=8)

    tk.Button(
        window,
        text="Login",
        bg="#287A63",
        fg="white",
        font=("Arial", 12, "bold"),
        width=20,
        command=lambda: login_admin(
            email_entry.get().strip(),
            password_entry.get(),
            window
        )
    ).pack(pady=25)


# =====================================
# ADMIN DASHBOARD
# =====================================

def open_admin_dashboard(admin):

    dashboard = tk.Toplevel()
    dashboard.title("Admin Dashboard")
    dashboard.geometry("900x600")
    dashboard.configure(bg="#F4F7FA")

    tk.Label(
        dashboard,
        text="Welcome, " + admin["full_name"],
        font=("Arial", 22, "bold"),
        bg="#F4F7FA",
        fg="#173B57"
    ).pack(pady=25)

    tk.Label(
        dashboard,
        text="ADMIN DASHBOARD",
        font=("Arial", 18, "bold"),
        bg="#F4F7FA",
        fg="#287A63"
    ).pack(pady=10)

    tk.Button(
        dashboard,
        text="View Registered Patients",
        bg="#173B57",
        fg="white",
        font=("Arial", 12, "bold"),
        width=30,
        command=lambda: show_admin_table(
            "Registered Patients",
            "SELECT * FROM users WHERE role = 'patient'"
        )
    ).pack(pady=15)

    tk.Button(
        dashboard,
        text="View All Appointments",
        bg="#287A63",
        fg="white",
        font=("Arial", 12, "bold"),
        width=30,
        command=lambda: show_admin_table(
            "All Appointments",
            "SELECT * FROM appointments"
        )
    ).pack(pady=15)


# =====================================
# ADMIN DATA TABLE
# =====================================

def show_admin_table(title, query):

    connection = create_connection()

    if connection is None:
        messagebox.showerror("Error", "Database connection failed.")
        return

    cursor = connection.cursor()

    try:
        cursor.execute(query)
        rows = cursor.fetchall()

        columns = [description[0] for description in cursor.description]

        table_window = tk.Toplevel()
        table_window.title(title)
        table_window.geometry("1000x500")

        tk.Label(
            table_window,
            text=title,
            font=("Arial", 18, "bold")
        ).pack(pady=15)

        frame = tk.Frame(table_window)
        frame.pack(fill="both", expand=True, padx=10, pady=10)

        tree = ttk.Treeview(
            frame,
            columns=columns,
            show="headings"
        )

        for column in columns:
            tree.heading(column, text=column)
            tree.column(column, width=130, anchor="center")

        scrollbar_y = ttk.Scrollbar(
            frame,
            orient="vertical",
            command=tree.yview
        )

        scrollbar_x = ttk.Scrollbar(
            frame,
            orient="horizontal",
            command=tree.xview
        )

        tree.configure(
            yscrollcommand=scrollbar_y.set,
            xscrollcommand=scrollbar_x.set
        )

        scrollbar_y.pack(side="right", fill="y")
        scrollbar_x.pack(side="bottom", fill="x")
        tree.pack(fill="both", expand=True)

        for row in rows:
            tree.insert("", "end", values=row)

        if not rows:
            messagebox.showinfo(
                "Information",
                "No records found."
            )

    except Exception as e:
        messagebox.showerror("Error", str(e))

    finally:
        cursor.close()
        connection.close()
