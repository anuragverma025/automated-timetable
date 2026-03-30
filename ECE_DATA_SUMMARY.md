# ECE Branch Data Setup (Jan-Apr 2026)

## Files Created

All ECE input files have been created in the `inputs/` folder:

### 1. combined_ece_jan_apr_2026.csv
- **Purpose**: Core course data for ECE branch
- **Semesters**: 2, 4, 6, 8 (even semesters only)
- **Total Courses**: 20 courses
- **Columns**: Department, Semester, Course Code, Course Name, L, T, P, S, C, Faculty, Schedule, total_students, 240

#### Courses by Semester:
- **Sem 2** (6 courses): Linear Algebra, Optimization, HSS/I&E, Data Structures and Algorithms, Computer Architecture, Network Analysis
- **Sem 4** (7 courses): HSS/I&E, Analog and Digital Communication, Linear Integrated Circuits, Control System, Digital Signal Processing, Embedded System Design, Introduction to VLSI Design
- **Sem 6** (6 courses): Wireless Communication + 5 Baskets (Reinforcement Learning, Computer Architecture for AI, Software Design, CMOS RF Circuit, Remote Sensing)
- **Sem 8** (1 course): Major Project

---

### 2. elective_ece_jan_apr_2026.csv
- **Purpose**: Open electives and basket options available per semester
- **Format**: Semester, electives list with capacity, faculty names, count

#### Electives Available:
- **Sem 2**: 12 open electives (Visual Design, Data Analytics, Sensor Technology, Blockchain, Linux, Cybersecurity, Financial Analytics, Quantum Physics, etc.)
- **Sem 4**: 6 electives (Digital Forensic, Embedded Intelligent Systems, OS, Edge AI, Causal Inference, Time Series Forecasting)
- **Sem 6**: 30 basket options (All Baskets 1-5 including Reinforcement Learning, NLP, DevSecOps, LLM, GPU Computing, etc.)

---

### 3. rooms_ece_jan_apr_2026.csv
- **Purpose**: Room inventory for classroom + lab allocation
- **Total Rooms**: 15 classrooms and labs
- **Columns**: RoomNo, Capacity, Type (Classroom/Lab)

#### Room Types:
- Classrooms (C103, C104): 40-45 capacity
- Labs (C302-C406, L106-L208): 20-50 capacity
- Specialized labs (L106, L107): 25 capacity

---

### 4. faculty_ece_jan_apr_2026.csv
- **Purpose**: Faculty roster for ECE department
- **Total Faculty**: 13 faculty members
- **Columns**: Faculty_Name, Department, Email, Phone

#### Key Professors:
- Dr. Anand Barangi, Dr. Dibyajyoti Guha, Dr. Prabhu Prasad, Dr. Jagdish D.N, Dr. Somen Bhattacharjee, Dr. Rajesh Kumar, Dr. Pankaj Kumar, Dr. Sibasankar Padhy, Dr. Prakash Pawar, Dr. Jagadeesha R Bhat, Dr. Nataraj

---

## How to Use ECE Data

### Option 1: Switch from CSE to ECE (Replace combined.csv)
```bash
# In project root, run:
python -c "
import shutil
shutil.copy('inputs/combined_ece_jan_apr_2026.csv', 'inputs/combined.csv')
print('Switched to ECE data')
"
```

### Option 2: Keep Multiple Branches (Add Branch Selector)
If you want to support CSE, DSAI, and ECE, we can:
1. Update `app.py` to add a branch selector endpoint
2. Provide API to switch between branch datasets
3. Update web UI to show branch dropdown

---

## Integration with Timetable Generator

The `TT_gen.py` already supports:
- Semesters [2, 4, 6, 8] for even-sem layout
- Basket configuration for courses
- Multi-faculty course scheduling

### To generate ECE timetable:
1. Copy `combined_ece_jan_apr_2026.csv` → `inputs/combined.csv`
2. Copy `elective_ece_jan_apr_2026.csv` → `inputs/elective.csv`
3. Copy `rooms_ece_jan_apr_2026.csv` → `inputs/rooms.csv`
4. Run: `python TT_gen.py`

---

## Branch Comparison

| Feature | CSE | DSAI | ECE |
|---------|-----|------|-----|
| Sem 2 Courses | 6 | 6 | 6 |
| Sem 4 Courses | 6 | 5 | 7 |
| Sem 6 Courses | 6 | 6 | 6 |
| Sem 8 Course | 1 (Major) | 1 (Major) | 1 (Major) |
| **Total Courses** | 19 | 18 | 20 |
| Electives (Sem 2) | 7 | 11 | 12 |
| Electives (Sem 4) | 6 | 6 | 6 |
| Electives (Sem 6) | 26 | 25 | 30 |
| **Total Rooms** | 18 | 18 | 15 |
| **Total Faculty** | 13 | 13 | 13 |

---

## Next Steps

1. **Multi-Branch Feature** (RECOMMENDED):
   - Update `app.py` to support branch selection
   - Add `/api/select-branch` endpoint
   - Update UI with branch dropdown
   - Load appropriate CSV based on selected branch

2. **Generate Branch-Specific Timetables**:
   - Copy each branch's CSV files
   - Run `TT_gen.py` for each branch
   - Validate output in `outputs/` folder

3. **Validate Timetables**:
   - Check semester 2/4/6/8 load correctly per branch
   - Verify electives appear in UI
   - Confirm faculty assignments are valid

---

## Status Summary

- **CSE**: `inputs/combined.csv` (currently active, even-sem only)
- **DSAI**: `inputs/combined_dsai_jan_apr_2026.csv` (ready to use)
- **ECE**: `inputs/combined_ece_jan_apr_2026.csv` (ready to use)
- All branches ready for production timetable generation
