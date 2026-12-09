# 📅 Attendance Analyzer

A modern desktop attendance management application built with Python, CustomTkinter, SQLite, and Matplotlib.

The application provides an interactive calendar interface for tracking attendance, managing holidays, and analyzing attendance statistics through visual charts.

## ✨ Features

### 📅 Interactive Calendar
- Monthly calendar view
- Navigate between months
- Responsive and resizable UI
- Color-coded attendance tracking

### ✅ Attendance Management
Mark any school day as:
- Present
- Absent
- Holiday

Attendance records are automatically saved in a local SQLite database.

### 🇱🇰 Sri Lankan Official Holidays
Includes built-in official Sri Lankan public holidays for:
- 2025
- 2026

Official holidays are automatically highlighted and protected from attendance marking.

### 🎉 Custom Holiday Management
Add your own:
- School holidays
- Vacation periods
- Special events
- Study leave periods

Supports date ranges for multi-day holidays.

### 📊 Attendance Analytics
View:
- Attendance percentage
- Present days count
- Absent days count
- Holiday count

Includes graphical analysis using Matplotlib.

### ⚙️ Settings
- Dark mode support
- Persistent settings storage
- Reset attendance database

---

## 🛠 Technologies Used

- Python 3
- CustomTkinter
- SQLite3
- Matplotlib
- Tkinter

---

## 📦 Installation

### Clone Repository

```bash
git clone https://github.com/YOUR_USERNAME/attendance-analyzer.git
cd attendance-analyzer
```

### Install Dependencies

```bash
pip install customtkinter matplotlib
```

SQLite3 and Tkinter are included with most Python installations.

---

## ▶️ Run Application

```bash
python new_attendance.py
```

---

## 🗄 Database Structure

The application automatically creates an SQLite database:

```text
attendance.db
```

### Tables

#### attendance

| Column | Type |
|----------|----------|
| date | TEXT |
| status | TEXT |

#### extra_holidays

| Column | Type |
|----------|----------|
| date | TEXT |
| name | TEXT |

#### settings

| Column | Type |
|----------|----------|
| key | TEXT |
| value | TEXT |

---

## 🎨 Color Legend

| Color | Meaning |
|---------|---------|
| 🟢 Green | Present |
| 🔴 Red | Absent |
| 🟣 Purple | Holiday |
| 🔵 Blue | Official Holiday |
| ⚫ Grey | Normal Day |
| 🟤 Brown | Weekend |

---

## 📈 Attendance Calculation

Attendance percentage is calculated as:

```text
Attendance % = (Present Days / Total School Days) × 100
```

Only weekdays are counted as school days.

Official holidays are excluded from attendance calculations.

---

## 🚀 Future Improvements

- Export reports to PDF
- Multiple student profiles
- Attendance history filtering
- Backup & restore functionality
- CSV/Excel export
- School timetable integration

---

## 📄 License

This project is licensed under the MIT License.

---

## 👨‍💻 Author

Created using Python, CustomTkinter, SQLite, and Matplotlib.

Feel free to fork, improve, and contribute to the project.
