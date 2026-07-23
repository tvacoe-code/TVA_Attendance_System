# 📋 TVA Attendance Management System

A modern Attendance Management System built with **Python**, **Streamlit**, and **SQLite**. This application allows employees to log in using their Employee Code, mark attendance, and view only their own attendance records, while administrators can manage all employee data and attendance records.

---

## 🚀 Features

### 👨‍💼 Employee
- Secure login using Employee Code
- Password authentication
- Mark Daily Attendance
- View Personal Attendance History
- Update Password

### 👨‍💻 Administrator
- Admin Login
- Add New Employees
- Edit Employee Details
- Delete Employees
- View All Attendance Records
- Search Attendance
- Export Attendance to Excel
- Dashboard with Statistics

---

## 🛠 Technology Stack

- Python 3.11+
- Streamlit
- SQLite Database
- Pandas
- OpenPyXL

---

## 📂 Project Structure

```
TVA_Attendance_System/
│
├── app.py
├── database.py
├── auth.py
├── attendance.py
├── employee.py
├── admin.py
├── utils.py
│
├── database/
│   └── attendance.db
│
├── exports/
│
├── requirements.txt
├── README.md
└── .gitignore
```

---

## 🔐 Login Credentials

### Administrator

| Username | Password |
|----------|----------|
| admin | admin123 |

---

### Employee

Username:
```
Employee Code
```

Password:
```
tva
```

Example:

Employee Code
```
EMP001
```

Password
```
tva
```

Employees can change their password after first login.

---

## 📦 Installation

Clone the repository

```bash
git clone https://github.com/tvacoe-code/TVA_Attendance_System.git
```

Go to project folder

```bash
cd TVA_Attendance_System
```

Create Virtual Environment

Windows

```bash
python -m venv venv
```

Activate

Command Prompt

```bash
venv\Scripts\activate
```

PowerShell

```powershell
.\venv\Scripts\Activate.ps1
```

Install Dependencies

```bash
pip install -r requirements.txt
```

Run Application

```bash
streamlit run app.py
```

---

## 📊 Database

SQLite database stores:

- Employees
- Login Credentials
- Attendance Records
- Admin Details

---

## 📈 Attendance Information

Attendance records include

- Employee Code
- Employee Name
- Date
- Check-In Time
- Check-Out Time
- Working Hours
- Status

---

## 📁 Export

Administrator can export attendance records to:

- Excel (.xlsx)

---

## 🔒 Security

- Password Authentication
- Employee-specific access
- Admin-only management pages
- SQLite database storage

---

## 📝 Future Improvements

- Face Recognition Attendance
- QR Code Attendance
- GPS Location Verification
- Email Notifications
- Leave Management
- Payroll Integration
- Monthly Attendance Reports
- PDF Export
- Dark Mode
- Mobile Responsive UI

---

## 👨‍💻 Developed By

**TVA COE**

Attendance Management System using Python & Streamlit.

---

## 📄 License

This project is intended for educational and organizational use.

---

## ⭐ GitHub

If you found this project useful, consider giving it a ⭐ on GitHub.

Repository:

https://github.com/tvacoe-code/TVA_Attendance_System