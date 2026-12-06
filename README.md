# 🎓 EduManage AI - Student Management System

A modern, animated and intelligent Student Management System
built using Python, MySQL, Streamlit and Data Analytics.

---

## 🚀 About The Project

EduManage AI is a complete Student Management System designed
to simplify academic administration.

It helps administrators manage students, courses, attendance,
fees and examination results through an interactive dashboard.

The application also provides data analytics, performance
visualization and report generation.

---

## ✨ Features

### 1. Dashboard

- Total Students
- Total Courses
- Attendance Overview
- Fee Collection
- Average Marks
- Recent Student Records
- Top Performing Students

### 2. Student Management

- Add Students
- View Students
- Search Students
- Update Student Details
- Delete Student Records

### 3. Course Management

- Add Courses
- View Courses
- Update Courses
- Delete Courses

### 4. Attendance Management

- Mark Attendance
- Present / Absent Tracking
- Update Attendance
- Attendance Percentage
- Attendance Reports

### 5. Fee Management

- Add Student Fees
- Paid / Pending Status
- Update Fee Records
- Delete Fee Records
- Fee Analytics

### 6. Examination Results

- Add Examination Results
- Update Marks
- Calculate Grades
- Pass / Fail Status
- Topper List
- Performance Reports

### 7. Advanced Analytics

- Student Performance Analysis
- Grade Distribution
- Attendance Analysis
- Performance Charts
- Academic Insights

### 8. Animated UI

- Dark Modern Theme
- Gradient Effects
- Animated Cards
- Glowing Buttons
- Smooth Transitions
- Loading Animations

### 9. Report Export

- CSV Export
- Excel Export
- PDF Reports
- Complete Excel Workbook

---

## 🛠️ Technologies Used

| Technology | Purpose             |
| ---------- | ------------------- |
| Python     | Core Programming    |
| MySQL      | Database Management |
| Streamlit  | User Interface      |
| Pandas     | Data Analysis       |
| NumPy      | Numerical Computing |
| Matplotlib | Data Visualization  |
| Plotly     | Interactive Charts  |
| ReportLab  | PDF Generation      |
| OpenPyXL   | Excel Export        |

---

## 📁 Project Structure

```text
EduManage-AI/
│
├── app.py
├── config.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── database/
│   ├── __init__.py
│   ├── connection.py
│   ├── setup.sql
│   ├── seed_data.py
│   └── queries.py
│
├── modules/
│   ├── __init__.py
│   ├── dashboard.py
│   ├── students.py
│   ├── courses.py
│   ├── attendance.py
│   ├── fees.py
│   └── results.py
│
├── analytics/
│   ├── __init__.py
│   ├── analysis.py
│   ├── charts.py
│   ├── performance.py
│   └── reports.py
│
├── animations/
│   ├── __init__.py
│   ├── styles.py
│   ├── effects.py
│   ├── transitions.py
│   └── loading.py
│
├── components/
│   ├── __init__.py
│   ├── sidebar.py
│   ├── navbar.py
│   ├── cards.py
│   └── ui.py
│
├── assets/
│   └── .gitkeep
│
├── data/
│   ├── students.csv
│   └── .gitkeep
│
├── utils/
│   ├── __init__.py
│   ├── helpers.py
│   ├── validators.py
│   └── export.py
│
└── exports/
```

---

## ⚙️ Installation Guide

### Step 1: Install Python

Install Python 3.10 or above.

Check Python version:

```bash
python --version
```

### Step 2: Clone Project

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

Open the project folder:

```bash
cd EduManage-AI
```

### Step 3: Create Virtual Environment

```bash
python -m venv venv
```

Activate on Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

### Step 4: Install Dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### Step 5: Configure MySQL

Open MySQL Workbench.

Execute the complete SQL file:

```text
database/setup.sql
```

Make sure the database is created successfully.

### Step 6: Configure Database Password

Open:

```text
config.py
```

Set your MySQL password or configure the DB_PASSWORD
environment variable.

### Step 7: Insert Sample Data

Run:

```bash
python -m database.seed_data
```

### Step 8: Run Application

```bash
streamlit run app.py
```

The application will open in your browser.

Default local address:

```text
http://localhost:8501
```

---

## 📊 Database Tables

| Table      | Description         |
| ---------- | ------------------- |
| students   | Student information |
| courses    | Course information  |
| attendance | Attendance records  |
| fees       | Fee payment records |
| results    | Examination results |

---

## 📈 Analytics

EduManage AI uses Pandas, NumPy and Matplotlib to analyze:

- Academic performance
- Average marks
- Grade distribution
- Top performing students
- Attendance percentages
- Course performance

---

## 🔐 Security Notes

- Keep database credentials private.
- Never upload real passwords to GitHub.
- Use environment variables for secrets.
- Validate user inputs before database operations.
- Use parameterized SQL queries.

---

## 🎯 Project Objectives

1. Simplify student administration.
2. Maintain academic records.
3. Track student attendance.
4. Manage student fees.
5. Analyze examination performance.
6. Generate downloadable reports.
7. Provide an interactive animated dashboard.

---

## 🔮 Future Improvements

- AI-powered student recommendations
- Student performance prediction
- Automated notifications
- Role-based login system
- Cloud database integration
- Advanced academic analytics

---

## 👨‍💻 Project Information

**Project Name:** EduManage AI

**Project Type:** Student Management System

**Version:** 1.0.0

**Programming Language:** Python

**Database:** MySQL

**Interface:** Streamlit

---

## 📜 License

This project is created for educational and learning purposes.
