
import tkinter as tk
from tkinter import ttk, messagebox
from datetime import date
from db_connection import create_connection


def open_booking(patient):

    window = tk.Toplevel()
    window.title("Book an Appointment")
    window.geometry("600x650")
    window.configure(bg="white")

    tk.Label(
        window,
        text="Book Your Appointment",
        font=("Arial", 22, "bold"),
        bg="white",
        fg="#173B57"
    ).pack(pady=20)

    form = tk.Frame(window, bg="white")
    form.pack(pady=10)

    # Doctor selection
    tk.Label(form, text="Select Doctor", bg="white").pack()
    doctor_box = ttk.Combobox(form, width=40, state="readonly")
    doctor_box.pack(pady=8)

    # Service selection
    tk.Label(form, text="Select Service", bg="white").pack()
    service_box = ttk.Combobox(form, width=40, state="readonly")
    service_box.pack(pady=8)

    # Date selection
    tk.Label(
        form,
        text="Appointment Date (YYYY-MM-DD)",
        bg="white"
    ).pack()

    date_entry = tk.Entry(form, width=43)
    date_entry.pack(pady=8)

    # Time slot selection
    tk.Label(form, text="Select Time Slot", bg="white").pack()
    slot_box = ttk.Combobox(form, width=40, state="readonly")
    slot_box.pack(pady=8)

    # Reason
    tk.Label(form, text="Reason for Appointment", bg="white").pack()
    reason_entry = tk.Entry(form, width=43)
    reason_entry.pack(pady=8)

    connection = create_connection()

    if connection is None:
        messagebox.showerror("Error", "Database connection failed.")
        window.destroy()
        return

    cursor = connection.cursor(dictionary=True)

    try:
        cursor.execute(
            "SELECT doctor_id, full_name, specialization "
            "FROM doctors WHERE is_active = TRUE"
        )
        doctors = cursor.fetchall()

        cursor.execute(
            "SELECT service_id, service_name FROM services"
        )
        services = cursor.fetchall()

        cursor.execute(
            "SELECT slot_id, start_time, end_time "
            "FROM time_slots WHERE is_active = TRUE"
        )
        slots = cursor.fetchall()

    except Exception as e:
        messagebox.showerror("Error", str(e))
        window.destroy()
        return

    finally:
        cursor.close()
        connection.close()

    doctor_map = {
        f'{d["full_name"]} - {d["specialization"]}': d["doctor_id"]
        for d in doctors
    }

    service_map = {
        s["service_name"]: s["service_id"]
        for s in services
    }

    slot_map = {
        f'{str(s["start_time"])} - {str(s["end_time"])}': s["slot_id"]
        for s in slots
    }

    doctor_box["values"] = list(doctor_map.keys())
    service_box["values"] = list(service_map.keys())
    slot_box["values"] = list(slot_map.keys())

    def book_appointment():

        selected_doctor = doctor_box.get()
        selected_service = service_box.get()
        selected_slot = slot_box.get()
        appointment_date = date_entry.get().strip()
        reason = reason_entry.get().strip()

        if not all([
            selected_doctor,
            selected_service,
            selected_slot,
            appointment_date
        ]):
            messagebox.showerror(
                "Error",
                "Please complete all required fields."
            )
            return

        try:
            booking_date = date.fromisoformat(appointment_date)

            if booking_date < date.today():
                messagebox.showerror(
                    "Invalid Date",
                    "Please select today or a future date."
                )
                return

        except ValueError:
            messagebox.showerror(
                "Invalid Date",
                "Enter the date in YYYY-MM-DD format."
            )
            return

        connection = create_connection()

        if connection is None:
            messagebox.showerror("Error", "Database connection failed.")
            return

        cursor = connection.cursor()

        try:
            query = """
                INSERT INTO appointments
                (patient_id, doctor_id, service_id, slot_id,
                 appointment_date, reason)
                VALUES (%s, %s, %s, %s, %s, %s)
            """

            cursor.execute(
                query,
                (
                    patient["user_id"],
                    doctor_map[selected_doctor],
                    service_map[selected_service],
                    slot_map[selected_slot],
                    booking_date,
                    reason
                )
            )

            connection.commit()

            messagebox.showinfo(
                "Success",
                "Appointment booked successfully!"
            )

            window.destroy()

        except Exception as e:
            connection.rollback()
            messagebox.showerror(
                "Booking Failed",
                "This doctor may already have a booking "
                "for the selected date and time.\n\n" + str(e)
            )

        finally:
            cursor.close()
            connection.close()

    tk.Button(
        window,
        text="Book Appointment",
        bg="#173B57",
        fg="white",
        font=("Arial", 12, "bold"),
        command=book_appointment
    ).pack(pady=25)



def open_my_appointments(patient):
    window = tk.Toplevel()
    window.title("My Appointments")
    window.geometry("900x500")
    window.configure(bg="white")

    tk.Label(
        window,
        text="My Appointments",
        font=("Arial", 22, "bold"),
        bg="white",
        fg="#173B57"
    ).pack(pady=20)

    columns = ("ID", "Doctor", "Service", "Date", "Time", "Status")

    tree = ttk.Treeview(
        window,
        columns=columns,
        show="headings",
        height=12
    )

    for column in columns:
        tree.heading(column, text=column)
        tree.column(column, width=125, anchor="center")

    tree.pack(padx=20, pady=10, fill="both", expand=True)

    def load_appointments():
        for item in tree.get_children():
            tree.delete(item)

        connection = create_connection()

        if connection is None:
            messagebox.showerror("Error", "Database connection failed.")
            return

        cursor = connection.cursor()

        query = """
            SELECT a.appointment_id,
                   d.full_name,
                   s.service_name,
                   a.appointment_date,
                   t.start_time,
                   t.end_time,
                   a.status
            FROM appointments a
            JOIN doctors d ON a.doctor_id = d.doctor_id
            JOIN services s ON a.service_id = s.service_id
            JOIN time_slots t ON a.slot_id = t.slot_id
            WHERE a.patient_id = %s
            ORDER BY a.appointment_date DESC
        """

        try:
            cursor.execute(query, (patient["user_id"],))

            for row in cursor.fetchall():
                tree.insert(
                    "",
                    "end",
                    values=(
                        row[0],
                        row[1],
                        row[2],
                        row[3],
                        f"{row[4]} - {row[5]}",
                        row[6]
                    )
                )

        except Exception as e:
            messagebox.showerror("Error", str(e))

        finally:
            cursor.close()
            connection.close()

    def cancel_appointment():
        selected = tree.selection()

        if not selected:
            messagebox.showwarning(
                "Select Appointment",
                "Please select an appointment first."
            )
            return

        values = tree.item(selected[0], "values")
        appointment_id = values[0]
        status = values[5]

        if status != "Booked":
            messagebox.showwarning(
                "Cannot Cancel",
                "Only booked appointments can be cancelled."
            )
            return

        if not messagebox.askyesno(
            "Confirm Cancellation",
            "Are you sure you want to cancel this appointment?"
        ):
            return

        connection = create_connection()

        if connection is None:
            messagebox.showerror("Error", "Database connection failed.")
            return

        cursor = connection.cursor()

        try:
            cursor.execute(
                """
                UPDATE appointments
                SET status = 'Cancelled'
                WHERE appointment_id = %s
                AND patient_id = %s
                AND status = 'Booked'
                """,
                (appointment_id, patient["user_id"])
            )

            connection.commit()

            if cursor.rowcount:
                messagebox.showinfo(
                    "Success",
                    "Appointment cancelled successfully!"
                )
            else:
                messagebox.showwarning(
                    "Not Updated",
                    "Appointment could not be cancelled."
                )

            load_appointments()

        except Exception as e:
            connection.rollback()
            messagebox.showerror("Error", str(e))

        finally:
            cursor.close()
            connection.close()

    tk.Button(
        window,
        text="Cancel Selected Appointment",
        bg="#B83232",
        fg="white",
        font=("Arial", 11, "bold"),
        command=cancel_appointment
    ).pack(pady=15)

    load_appointments()













