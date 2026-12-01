# 🏥 Clinic Appointment Booking Management System

## 📌 About the Project

The **Clinic Appointment Booking Management System** is a desktop-based application developed using Python, Tkinter, and MySQL. It helps patients book and manage clinic appointments easily while allowing administrators to manage patient and appointment records.

The system provides a simple graphical user interface for appointment booking, patient registration, login, and appointment management.

## ✨ Features

- Patient registration and login
- Admin login
- Patient dashboard
- Book clinic appointments
- Select doctors, services, dates, and available time slots
- View personal appointment history
- Cancel appointments
- Admin dashboard
- View registered patients
- View all appointments
- MySQL database integration

## 🛠️ Technologies Used

- **Programming Language:** Python
- **GUI:** Tkinter
- **Database:** MySQL
- **Database Connectivity:** MySQL Connector/Python

## 🗄️ Database Design

The project uses five MySQL tables:

1. `users`
2. `doctors`
3. `services`
4. `time_slots`
5. `appointments`

## 📂 Project Structure

```text
Clinic-Appointment-Booking-System/
│
├── main.py
├── login.py
├── register.py
├── appointments.py
├── db_connection.py
├── screenshots/
│
└── README.md
```

*The structure above is illustrative; adjust it to match the actual files in the repository.*

## ⚙️ Installation and Setup

### 1. Install Python

Download and install Python from [python.org](https://www.python.org/).

### 2. Install MySQL

Install and configure MySQL on your system.

### 3. Install MySQL Connector

```bash
pip install mysql-connector-python
```

### 4. Configure the Database

- Create the MySQL database named `appointment_booking`.
- Create the required five tables.
- Configure your local database connection details in `db_connection.py`.

**Note:** Never upload actual database passwords or private patient information to GitHub.

### 5. Run the Application

Open the project folder in a terminal and execute:

```bash
python main.py
```

## 📸 Screenshots

Screenshots of the application's interface and features are available in the `screenshots` folder.

## 🎯 Project Objective

The main objective of this project is to simplify clinic appointment management by providing an organized platform for patients and administrators.

## 🚀 Future Enhancements

- Email and SMS appointment notifications
- Online payment integration
- Appointment reminders
- Doctor availability management
- Improved security and authentication

## 👩‍💻 Developed By

**N.J. Shivani**

- Roll Number: 26IT155
- Department: Information Technology
- KPR Institute of Engineering and Technology

---

⭐ If you find this project useful, consider giving it a star!
