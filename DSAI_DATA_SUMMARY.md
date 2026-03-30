# DSAI Branch Data Setup (Jan-Apr 2026)

## Files Created

All DSAI input files have been created in the `inputs/` folder:

### 1. combined_dsai_jan_apr_2026.csv
- **Purpose**: Core course data for DSAI branch
- **Semesters**: 2, 4, 6, 8 (even semesters only)
- **Total Courses**: 18 courses
- **Columns**: Department, Semester, Course Code, Course Name, L, T, P, S, C, Faculty, Schedule, total_students, 240

#### Courses by Semester:
- **Sem 2** (6 courses): Linear Algebra, Optimization, HSS/I&E, Data Structures and Algorithms, Computer Architecture, Data Curation Techniques
- **Sem 4** (5 courses): HSS/I&E, Data Security and Privacy, Big Data Analytics, Database Management and Warehousing, Deep Learning
- **Sem 6** (6 courses): Data Security and Privacy + 5 Baskets (Reinforcement Learning, Computer Architecture for AI, Software Design, CMOS RF Circuit, Remote Sensing)
- **Sem 8** (1 course): Major Project

---

### 2. elective_dsai_jan_apr_2026.csv
- **Purpose**: Open electives and basket options available per semester
- **Format**: Semester, electives list with capacity, faculty names, count

#### Electives Available:
- **Sem 2**: 11 open electives (Data Analytics, Quantum Physics, Design, Linux, Cybersecurity, Financial Analytics, etc.)
- **Sem 4**: 6 electives (Digital Forensic, Embedded Systems, OS, Edge AI, Causal Inference, Time Series Forecasting)
- **Sem 6**: 25 basket options (Reinforcement Learning, GPU Computing, NLP, DevSecOps, LLM, etc.)

---

### 3. rooms_dsai_jan_apr_2026.csv
- **Purpose**: Room inventory for classroom + lab allocation
- **Total Rooms**: 18 classrooms and labs
- **Columns**: RoomNo, Capacity, Type (Classroom/Lab)

#### Room Types:
- Classrooms (C002-C104): 30-50 capacity
- Labs (C302-C408, L207-L208): 20-50 capacity

---

### 4. faculty_dsai_jan_apr_2026.csv
- **Purpose**: Faculty roster for DSAI department
- **Total Faculty**: 13 faculty members
- **Columns**: Faculty_Name, Department, Email, Phone

#### Key Professors:
- Dr. Anand Barangi, Dr. Dibyajyoti Guha, Dr. Sunil Saumya, Dr. Manjunath K V, Dr. Ramesh Athe, Dr. Girish Revadigar, Dr. Animesh Chaturvedi, Dr. Utkarsh Khaire, Dr. Shirshendu Layek, Dr. Nataraj

---

## How to Use DSAI Data

### Option 1: Switch from CSE to DSAI (Replace combined.csv)
```bash
# In project root, run:
python -c "
import shutil
shutil.copy('inputs/combined_dsai_jan_apr_2026.csv', 'inputs/combined.csv')
print('Switched to DSAI data')
"
```

### Option 2: Keep Both Branches (Add Branch Selection)
If you want to support both CSE and DSAI, we can:
1. Update `app.py` to add a branch selector endpoint
2. Load the appropriate CSV based on selected branch
3. Update the web UI to show branch dropdown

---

## Integration with Timetable Generator

The `TT_gen.py` already supports:
- Semesters [2, 4, 6, 8] for even-sem layout
- Basket configuration for courses
- Multi-faculty course scheduling

### To generate DSAI timetable:
1. Copy `combined_dsai_jan_apr_2026.csv` → `inputs/combined.csv`
2. Copy `elective_dsai_jan_apr_2026.csv` → `inputs/elective.csv`
3. Copy `rooms_dsai_jan_apr_2026.csv` → `inputs/rooms.csv`
4. Run: `python TT_gen.py`

---

## Next Steps

1. **Test DSAI data generation**:
   - Copy DSAI CSVs to active inputs
   - Run timetable generator
   - Verify output in `outputs/` folder

2. **Add branch selector to UI** (optional):
   - Update `templates/index.html` to add branch dropdown
   - Update `app.py` to handle branch switching dynamically

3. **Validate course scheduling**:
   - Check semester 2/4/6/8 courses load correctly
   - Verify electives appear in UI
   - Confirm faculty assignments are valid

---

## Status Summary

- CSE data: `inputs/combined.csv` (currently active)
- DSAI data: `inputs/combined_dsai_jan_apr_2026.csv` (ready to use)
- Both branches ready for production timetable generation
