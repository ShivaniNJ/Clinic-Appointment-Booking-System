
import tkinter as tk
from tkinter import ttk

from register import open_registration
from login import open_login, open_admin_login


# ==============================
# MAIN APPLICATION WINDOW
# ==============================

root = tk.Tk()
root.title("Clinic Appointment Booking Management System")
root.geometry("1000x650")
root.configure(bg="#F4F7FA")
root.resizable(False, False)


# ==============================
# HEADING
# ==============================

title = tk.Label(
    root,
    text="CLINIC APPOINTMENT BOOKING SYSTEM",
    font=("Arial", 22, "bold"),
    bg="#F4F7FA",
    fg="#173B57"
)
title.pack(pady=30)


# ==============================
# SUBTITLE
# ==============================

subtitle = tk.Label(
    root,
    text="Welcome to Our Clinic",
    font=("Arial", 14),
    bg="#F4F7FA",
    fg="#555555"
)
subtitle.pack(pady=5)


# ==============================
# MAIN CONTENT FRAME
# ==============================

content = tk.Frame(
    root,
    bg="white",
    padx=40,
    pady=35
)
content.pack(pady=45)


welcome = tk.Label(
    content,
    text="Manage Your Healthcare Appointments",
    font=("Arial", 18, "bold"),
    bg="white",
    fg="#173B57"
)
welcome.pack(pady=15)


description = tk.Label(
    content,
    text="Book appointments, view doctors and manage your visits.",
    font=("Arial", 11),
    bg="white",
    fg="#555555"
)
description.pack(pady=10)


# ==============================
# BUTTON STYLE
# ==============================

style = ttk.Style()

style.configure(
    "Clinic.TButton",
    font=("Arial", 12, "bold"),
    padding=12
)


# ==============================
# PATIENT LOGIN BUTTON
# ==============================

login_button = ttk.Button(
    content,
    text="Patient Login",
    style="Clinic.TButton",
    command=open_login
)
login_button.pack(fill="x", pady=12)


# ==============================
# PATIENT REGISTRATION BUTTON
# ==============================

register_button = ttk.Button(
    content,
    text="New Patient Registration",
    style="Clinic.TButton",
    command=open_registration
)
register_button.pack(fill="x", pady=12)


# ==============================
# ADMIN LOGIN BUTTON
# ==============================

admin_button = ttk.Button(
    content,
    text="Admin Login",
    style="Clinic.TButton",
    command=open_admin_login
)
admin_button.pack(fill="x", pady=12)


# ==============================
# RUN APPLICATION
# ==============================

root.mainloop()
