# Automated TimeTable Generator

A comprehensive Flask-based solution for **automatic timetable generation**, **exam scheduling**, and **seating arrangements** for educational institutions. Designed to handle complex scheduling constraints including breaks, room capacity, faculty availability, and cross-departmental elective baskets.

---

## 🎯 Features

### 1. **Class Timetable Generation** (`TT_gen.py`)
- Automatic scheduling of:
  - **Lectures (LEC)** - Configurable duration (default: 90 min)
  - **Tutorials (TUT)** - Configurable duration (default: 60 min)
  - **Practical/Lab Sessions (LAB)** - Configurable duration (default: 120 min)
  - **Self-Study (SS)** - Configurable duration (default: 60 min)

### 2. **Cross-Department Elective Baskets**
- Support for semester-wise basket categories (B1, B2, B3, B4)
- Multiple electives per basket (1st, 3rd, 5th, 7th semesters)
- Shared classroom slots across departments (CSE, DSAI, ECE)
- Faculty assignment per elective
- Configurable multiple rooms per elective basket

### 3. **Exam Scheduling** (`scheduler_1.py` / `app3.py`)
- Generate exam schedules from student roll numbers
- Dynamic room capacity division
- Special room handling (C403-C408 divisions)
- Student grouping and balancing
- Multiple exam slots per day (Morning/Evening)
- Comprehensive verification reports

### 4. **Seating Arrangements** (Built-in)
- Two modes: **BENCH** (all groups per seat) and **INDIVIDUAL** (alternating groups)
- Support for multiple examination groups (A, B, C, D)
- Automatic roll number assignment by group

### 5. **Scheduling Constraints**
- ✅ Morning break (10:30 - 10:45)
- ✅ Lunch break (13:00 - 14:00)
- ✅ Lecture/Tutorial evening break (15:30 - 15:40)
- ✅ Minor slot handling
- ✅ Faculty availability tracking
- ✅ Room occupancy conflicts
- ✅ Course component conflicts (no lecture + tutorial same day for auditorium)

### 6. **Output Exports**
- Student timetables (per semester/department)
- Teacher timetables (all courses assigned)
- Room availability status (free/occupied per slot)
- Elective basket information sheets
- Excel workbooks with color-coded schedules
- Unscheduled components report (if any exist)

---

## 📋 Prerequisites

- **Python 3.8+**
- **pip** (Python package manager)
- **Windows/Linux/MacOS**

---

## 🚀 Installation

### 1. Clone or Download the Project
```bash
cd Automated-TimeTable
```

### 2. Create a Virtual Environment (Recommended)
```bash
python -m venv .venv
.venv\Scripts\activate  # Windows
source .venv/bin/activate  # Linux/Mac
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

**Installed packages:**
- Flask (3.1.3) - Web framework
- pandas (3.0.1) - Data processing
- openpyxl (3.1.5) - Excel file handling
- Werkzeug (3.1.7) - WSGI utilities

---

## 📂 Project Structure

```
Automated-TimeTable/
├── app.py                          # Main Flask web application (Class timetable generation)
├── app3.py                         # Alternative Flask app (Exam scheduler)
├── TT_gen.py                       # Core timetable generation engine
├── ExamTimeTable.py                # Exam-specific scheduling logic
├── scheduler_1.py                  # Exam schedule generator (CLI)
├── config.json                     # Configuration settings (breaks, durations, time slots)
├── requirements.txt                # Python dependencies
│
├── inputs/                         # Input data folder
│   ├── combined.csv               # Course master data
│   ├── elective.csv               # Cross-dept elective definitions
│   └── rooms.csv                  # Room inventory and types
│
├── outputs/                        # Generated timetables (auto-created)
│   ├── student_timetables.xlsx
│   ├── teacher_timetables.xlsx
│   ├── room_availability.xlsx
│   ├── electives_output.xlsx
│   └── unscheduled_components.xlsx
│
├── uploads/                        # Configuration file storage
│   └── configurations.json
│
├── uploadsElectiveExam/           # Exam scheduler inputs
│   ├── courses.xlsx
│   ├── rooms.xlsx
│   └── faculty.csv
│
├── templates/                      # HTML templates (if using web UI)
│   └── index.html
│
└── app3/                           # Exam scheduler UI assets
    ├── index.html
    └── view.html
```

---

## 🏃 Usage

### **Option 1: Web Interface (Recommended)**

#### Start the main application:
```bash
.venv\Scripts\python.exe app.py
```

Open your browser and navigate to:
- **http://localhost:5000**

#### Features:
- Upload `combined.csv`, `elective.csv`, `rooms.csv`
- View all courses and electives
- Configure timetable parameters
- Generate timetables with one click
- Download generated files

#### Start the exam scheduler:
```bash
.venv\Scripts\python.exe app3.py
```

Navigate to: **http://localhost:5000**

---

### **Option 2: Command-Line Interface**

#### Generate exam schedule:
```bash
python scheduler_1.py 2026-03-02 --courses_per_room 2
```

**Arguments:**
- `date`: Start date in `YYYY-MM-DD` format
- `--courses_per_room`: Number of courses per room (default: 2)

**Output:** `output/exam_schedule_2026-03-02.xlsx`

---

### **Option 3: Direct Python Execution**

```python
# In Python shell
import TT_gen
output_file = TT_gen.generate_all_timetables()
print(f"Timetables generated: {output_file}")
```

---

## 📊 Input File Formats

### **1. combined.csv** (Course Master Data)
```
Department,Semester,Course Code,Course Name,L,T,P,S,Faculty,240
CSE,1,CS101,Programming Basics,2,1,0,1,Dr. Smith,
DSAI,1,DA101,Data Science Intro,2,1,1,1,Dr. Jones,
ECE,1,EC101,Circuit Design,2,0,2,1,Dr. Williams,240
```

**Columns:**
- `Department`: CSE, DSAI, ECE, etc.
- `Semester`: 1-8
- `Course Code`: Unique identifier
- `Course Name`: Full course name
- `L`: Lecture hours/week
- `T`: Tutorial hours/week
- `P`: Practical hours/week
- `S`: Self-study hours/week
- `Faculty`: Faculty name(s) (use `&` to split for sections)
- `240`: Yes/No for auditorium courses (240-seater rooms)

### **2. elective.csv** (Cross-Department Electives)
```
Semester,Electives,Faculty,N
1st Semester,AI 101 & ML 101 & DL 101,Dr. A & Dr. B & Dr. C,3
5th(B1),CE 501 & SE 501,Dr. D & Dr. E,2
7th(B2),Cloud 701 & Web 701,Dr. F & Dr. G,2
```

**Columns:**
- `Semester`: 1st, 3rd, 5th(B1), 5th(B2), 7th(B1), 7th(B2), 7th(B3), 7th(B4)
- `Electives`: Comma/comma-separated course names
- `Faculty`: Corresponding faculty (separated by `&`)
- `N`: Rooms to allocate per basket slot (optional)

### **3. rooms.csv** (Room Inventory)
```
roomNumber,type
LH101,LECTURE_ROOM
LAB201,COMPUTER_LAB
AUD501,SEATER_240
```

**Columns:**
- `roomNumber`: Room code/name
- `type`: LECTURE_ROOM, COMPUTER_LAB, SEATER_120, SEATER_240

---

## ⚙️ Configuration (config.json)

Customize scheduling parameters:

```json
{
    "days": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"],
    "LECTURE_MIN": 120,
    "LAB_MIN": 120,
    "TUTORIAL_MIN": 60,
    "SELF_STUDY_MIN": 60,
    "MORNING_BREAK_START": "10:30",
    "MORNING_BREAK_END": "10:45",
    "LUNCH_BREAK_START": "13:00",
    "LUNCH_BREAK_END": "14:00",
    "LECTURE_TUTORIAL_BREAK_START": "15:30",
    "LECTURE_TUTORIAL_BREAK_END": "15:40",
    "TIME_SLOTS": [
        ["07:30", "09:00"],
        ["09:00", "09:30"],
        ...
    ],
    "USE_CUSTOM_SLOTS": false
}
```

**Modifiable via Web UI:** `/api/config` endpoint

---

## 📤 Output Files

### **1. student_timetables.xlsx**
- Separate sheets per department/semester/section
- Color-coded by course
- Shows: Day, Time, Course Code, Course Name, Faculty, Room, Type (LEC/TUT/LAB/SS)

### **2. teacher_timetables.xlsx**
- Separate sheet per faculty member
- Lists all assigned courses with timings and room numbers

### **3. room_availability.xlsx**
- Room occupancy status per day/slot
- FREE (green), OCCUPIED (red), BREAK (gray)
- Useful for identifying additional resource constraints

### **4. electives_output.xlsx**
- Summary of all elective baskets
- Semester, Basket, Electives, Faculty, Rooms per slot

### **5. unscheduled_components.xlsx** (If conflicts exist)
- Courses/components that couldn't be scheduled
- Reason for non-scheduling
- Helps identify conflicts or resource shortages

---

## 🔧 API Endpoints (Web Interface)

### GET/POST Endpoints:

| Endpoint | Method | Purpose |
|----------|--------|---------|
| `/` | GET | Home page |
| `/api/courses` | GET | List all courses |
| `/api/electives` | GET | List all electives |
| `/api/config` | GET/POST | Get/Update config |
| `/api/generate` | POST | Generate timetables |
| `/api/outputs` | GET | List generated files |
| `/api/download/<filename>` | GET | Download single file |
| `/api/download/all` | GET | Download all as ZIP |

**Example:**
```bash
curl http://localhost:5000/api/courses
curl -X POST http://localhost:5000/api/config -H "Content-Type: application/json" -d '{"LECTURE_MIN": 90}'
```

---

## 🎓 Advanced Features

### **Multi-Section Support**
- CSE department 1st, 3rd, 5th semesters: Automatic split into Section A & B
- Other departments: Single section per semester
- Faculty assignment per section (supports `&` split)

### **Auditorium Courses**
- Courses marked with `240=Yes` in `combined.csv`
- Automatically assigned to 240-seater rooms
- Shared across all departments for same semester
- Same lecture/tutorial slot across departments

### **Basket Electives**
- Automatically schedules 2 lectures + 1 tutorial per basket
- Each elective gets unique room within basket slot
- Faculty assignment per elective
- Ensures no conflicts with core courses

### **Faculty Load Balancing**
- Tracks faculty availability by day/time slot
- Minimum 2-hour gap between assignments
- Prevents over-scheduling

---

## 🐛 Troubleshooting

### **Problem: "combined.csv not found"**
- **Solution:** Ensure `combined.csv` is in the `inputs/` folder

### **Problem: "No auditorium rooms available"**
- **Solution:** Add rooms with `type=SEATER_240` to `rooms.csv`

### **Problem: "Courses left unscheduled"**
- **Solution:** 
  - Increase `TIME_SLOTS` in `config.json`
  - Add more rooms to `rooms.csv`
  - Reduce course durations (LECTURE_MIN, LAB_MIN, etc.)
  - Check `unscheduled_components.xlsx` for specific conflicts

### **Problem: "Cannot schedule basket electives"**
- **Solution:**
  - Ensure `elective.csv` exists in `inputs/`
  - Check semester format matches (e.g., "1st Semester", "5th(B1)")
  - Verify faculty and elective names are non-empty

### **Problem: Flask server not starting**
- **Solution:**
  ```bash
  .venv\Scripts\python.exe -m pip install --upgrade Flask
  ```

### **Problem: Excel files cannot be opened**
- **Solution:** Ensure openpyxl is installed and updated
  ```bash
  pip install --upgrade openpyxl
  ```

---

## 📋 Example Workflow

### Step 1: Prepare Input Files
```
inputs/
├── combined.csv       (your course master)
├── elective.csv       (your elective definitions)
└── rooms.csv          (your room inventory)
```

### Step 2: Start Web Server
```bash
.venv\Scripts\python.exe app.py
```

### Step 3: Access Web UI
Navigate to `http://localhost:5000`

### Step 4: Upload & Configure
- View courses and electives
- Adjust break times and durations in Settings
- Click "Generate Timetables"

### Step 5: Download Results
- Download individual files or ZIP of all outputs
- Open Excel files to review timetables

### Step 6: Verify & Export
- Check for unscheduled components
- Adjust config if needed and regenerate
- Share student/teacher timetables

---

## 🔐 Performance Notes

- **Large datasets (500+ courses):** ~10-30 seconds generation time
- **Room scheduling:** O(n·m) complexity (n=courses, m=time slots)
- **Elective baskets:** Resolved independently, then merged with core
- **Memory:** ~100-200 MB for typical institution (3 depts, 8 semesters)

---

## 📝 License & Credits

**Developed for:** Automated academic scheduling in educational institutions

**Technologies Used:**
- Flask (Web framework)
- pandas (Data processing)
- openpyxl (Excel generation)
- Python 3.8+

---

## 🤝 Support & Contribution

For issues, suggestions, or contributions:
1. Check the **Troubleshooting** section above
2. Review `outputs/unscheduled_components.xlsx` for scheduling conflicts
3. Verify input file formats match the examples
4. Ensure `config.json` has valid time ranges

---

## 📌 Quick Reference

### Commands:
```bash
# Start main web app (class timetable generation)
python app.py

# Start exam scheduler
python app3.py

# Generate exam schedule (CLI)
python scheduler_1.py 2026-03-02 --courses_per_room 2

# Check dependencies
pip list

# Update a package
pip install --upgrade Flask
```

### Key Files to Edit:
- **config.json** — Break times, durations, time slots
- **combined.csv** — Course and faculty data
- **elective.csv** — Elective basket definitions
- **rooms.csv** — Room inventory and types

---

**Version:** 1.0  
**Last Updated:** March 2026  
**Status:** Production Ready ✅
