
import tkinter as tk
from tkinter import messagebox
from db_connection import create_connection
import hashlib


def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()


def register_patient(name, email, phone, password):
    if not name or not email or not phone or not password:
        messagebox.showerror("Error", "Please fill in all fields.")
        return

    if "@" not in email:
        messagebox.showerror("Error", "Enter a valid email address.")
        return

    connection = create_connection()

    if connection is None:
        messagebox.showerror("Error", "Database connection failed.")
        return

    try:
        cursor = connection.cursor()

        query = """
        INSERT INTO users (full_name, email, phone, password_hash, role)
        VALUES (%s, %s, %s, %s, 'patient')
        """

        cursor.execute(
            query,
            (name, email, phone, hash_password(password))
        )

        connection.commit()
        messagebox.showinfo("Success", "Registration successful!")

    except Exception as e:
        connection.rollback()
        messagebox.showerror("Registration Error", str(e))

    finally:
        cursor.close()
        connection.close()


def open_registration():
    window = tk.Toplevel()
    window.title("Patient Registration")
    window.geometry("450x500")
    window.configure(bg="white")

    tk.Label(
        window,
        text="Patient Registration",
        font=("Arial", 20, "bold"),
        bg="white",
        fg="#173B57"
    ).pack(pady=25)

    fields = {}

    for label in ["Full Name", "Email", "Phone", "Password"]:
        tk.Label(
            window,
            text=label,
            bg="white",
            font=("Arial", 11)
        ).pack()

        entry = tk.Entry(
            window,
            width=35,
            show="*" if label == "Password" else ""
        )
        entry.pack(pady=8)
        fields[label] = entry

    tk.Button(
        window,
        text="Register",
        bg="#173B57",
        fg="white",
        font=("Arial", 12, "bold"),
        command=lambda: register_patient(
            fields["Full Name"].get(),
            fields["Email"].get(),
            fields["Phone"].get(),
            fields["Password"].get()
        )
    ).pack(pady=25)
