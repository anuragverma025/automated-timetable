# Implementation Guide - Consolidated Teacher Timetables

## ✅ What's Been Done

### 1. **Elective Assignment Mapping Created**
   - File: `inputs/elective_assignment.csv`
   - Contains: 95 electives across 4 even semesters (2nd, 4th, 6th, 8th)
   - Teachers: 29 unique normalized teacher names
   - Distribution:
     - 2nd semester: 23 electives
     - 4th semester: 12 electives  
     - 6th semester: 58 electives
     - 8th semester: 2 electives

### 2. **Teacher Name Normalization**
   - Mapping: 63 rules to normalize variations
   - Example: "Dr. Abdul" + "Dr. Abdul Wahid" → All become "Dr. Abdul Wahid"
   - Applied in: `TT_gen.py` and `app.py`

### 3. **Merged Teacher Entry Filtering**
   - System now detects: "Dr. A & Dr. B" entries
   - Action: Automatically removes and splits into separate teachers
   - Each teacher gets their own timetable
   - No mixed entries in final output

### 4. **Core + Elective Consolidation**
   - Each teacher's workbook includes:
     - **Sheet 1**: Weekly timetable (shows core courses)
     - **Sheet 2**: "Electives" reference (lists electives assigned)
   - Title updated to: "[TeacherName] — Weekly Timetable (Core + Elective)"

---

## ⚠️ IMPORTANT: Verify Elective Mapping

The current `elective_assignment.csv` uses **round-robin distribution** of electives to teachers. 

**To verify/correct the mapping:**

### Option A: Review Current Mapping
1. Open `inputs/elective_assignment.csv` in Excel/LibreOffice Calc
2. Check if teacher assignments match your records
3. Current top assignments:
   - Dr. Abdul Wahid: 6 electives
   - Dr. Siddharth R: 6 electives
   - Dr. Nataraj: 6 electives

### Option B: Provide Correct Mapping
If you have the correct teacher-to-elective mapping:
1. **Replace the CSV** with correct assignments, OR
2. **Edit the CSV manually** to fix incorrect assignments
3. Format should be: `semester,elective_name,teacher,students_count,branch`

### Option C: Adjust Mapping Using Script
If you have specific assignment rules, modify `generate_elective_mapping.py`:
- Line 33: Change assignment logic from `faculty_list[i % len(faculty_list)]` to your rule

---

## 🔧 Next Steps to Generate New Timetables

Once you've verified/corrected the elective mapping:

```bash
# 1. Run the timetable generator
python TT_gen.py

# This will create/update:
#   - outputs/teacher_timetables.xlsx (with Core + Elective courses)
#   - outputs/timetable_all_departments.xlsx
#   - outputs/unscheduled_courses.xlsx
#   - outputs/electives_output.xlsx
```

### What You'll Get
- **teacher_timetables.xlsx**:
  - One sheet per teacher (50+ unique teachers, no merged entries)
  - Each sheet shows their weekly timetable grid
  - Each teacher has an "Electives" reference sheet
  - Title: "[Teacher] — Weekly Timetable (Core + Elective)"

---

## 🧪 Testing the Updates

### Test 1: Verify No Merged Entries
```bash
# Check the teacher list via API
curl http://localhost:5000/api/teachers

# Should return 54 individual teachers
# Should NOT contain: "Dr. A & Dr. B" style entries
```

### Test 2: Verify Electives
```bash
# Check electives for DSAI branch
curl http://localhost:5000/api/electives?branch=DSAI

# Should return 46 unique electives (all even semesters)
# Each with single normalized teacher name
```

### Test 3: Check Teacher Timetables
```bash
# Download teacher timetable
curl http://localhost:5000/api/download/teacher/Dr.%20Abdul%20Wahid

# Should contain:
# - Core courses assigned to Dr. Abdul Wahid
# - "Electives" reference sheet with electives they teach
```

### Test 4: Inspect Generated File
```bash
# Open in Excel:
#   outputs/teacher_timetables.xlsx
#
# Verify:
# ✓ No sheets for merged names like "Dr. A & Dr. B"
# ✓ Each teacher has ~3-5 sheets (timetable + electives)
# ✓ Electives sheet lists assigned courses
# ✓ Title bar says "(Core + Elective)"
```

---

## 📋 Elective Mapping Review Checklist

### For Each Semester:

**2nd Semester** (23 electives, check DSAI and ECE versions):
- [ ] Introduction to Data Analytics → Dr. Abdul Wahid ✓
- [ ] Principles of Quantum Physics → Dr. Sandesh P ✓
- [ ] Visual Design → Dr. Shirshendu Layek ✓
- [ ] (Review other assignments)

**4th Semester** (12 electives):
- [ ] Digital Forensic → Dr. Abdul Wahid ✓
- [ ] Embedded Intelligent Sensing Systems → Dr. Sibasankar Padhy ✓
- [ ] (Review others)

**6th Semester** (58 electives):
- [ ] Reinforcement Learning → Dr. Dibyajyoti Guha ✓
- [ ] GPU Computing → Dr. Nataraj ✓
- [ ] (Review others)

**8th Semester** (2 electives):
- [ ] Major Project assignments

---

## 🔄 If Adjustments Needed

### Quick Fix (Edit CSV)
```
1. Open inputs/elective_assignment.csv
2. Find incorrect row
3. Change teacher name (ensure it's in TEACHER_NORMALIZATION)
4. Save
5. Run: python TT_gen.py
```

### Complete Regeneration (If CSV format changed)
```
1. Update raw CSV files in inputs/
2. Run: python generate_elective_mapping.py
3. Review generated elective_assignment.csv
4. Adjust if needed
5. Run: python TT_gen.py
```

---

## 📞 Troubleshooting

### Issue: "Faculty TBD" appearing in timetables
- **Cause**: Some courses have no assigned faculty
- **Fix**: Update source CSV with actual faculty names
- **Prevention**: Check combined_*.csv files for empty faculty columns

### Issue: Teacher appears with different names in different sheets
- **Cause**: Normalization mapping incomplete
- **Fix**: Add missing mapping to TEACHER_NORMALIZATION dict (both files)
- **Regenerate**: python TT_gen.py

### Issue: Electives not appearing in teacher timetables
- **Cause**: load_electives_from_mapping() not finding CSV
- **Fix**: Verify inputs/elective_assignment.csv exists and is readable
- **Check**: console output should show "Loaded X electives"

---

## 📊 Before/After Comparison

| Metric | Before | After |
|--------|--------|-------|
| Teacher Entries | 54+ with variations | 54 unique normalized |
| Merged Entries | "Dr. A & Dr. B" present | Removed, split to individuals |
| Teacher Files | Separate for core/elective | Combined with reference sheet |
| Electives | 1st, 3rd, 5th, 7th semesters | 2nd, 4th, 6th, 8th semesters |
| Name Normalization | 10 mappings | 63 comprehensive mappings |

---

## ✨ Key Features

### Consolidated View
- Teachers download ONE file (not multiple)
- File contains their core courses + electives reference
- Clear, organized with multiple sheets

### Automated Deduplication
- "Dr. Abdul" + "Dr. Abdul Wahid" → Automatically merged to one teacher
- Avoids confusion, duplicate entries, conflicting assignments

### Even Semester Focus
- Filters to only 2nd, 4th, 6th, 8th semesters
- Removes odd semesters (1st, 3rd, 5th, 7th)
- Consistent across all APIs and exports

### No Merged Faculty
- Removes entries like "Dr. Pramod & Dr. Abdul"
- Each teacher gets individual timetable
- Cleaner, less confusing for teachers

---

## 📝 Files Reference

| File | Purpose | Status |
|------|---------|--------|
| inputs/elective_assignment.csv | Elective-to-teacher mapping | ✅ Created |
| generate_elective_mapping.py | Mapping generator script | ✅ Ready |
| verify_elective_mapping.py | Validation script | ✅ Ready |
| TT_gen.py | Main scheduler (updated) | ✅ Updated |
| app.py | API layer (updated) | ✅ Updated |
| UPDATES_SUMMARY.md | Detailed technical summary | ✅ Created |
| outputs/teacher_timetables.xlsx | Teacher workbooks | 🔄 Ready to generate |

---

## 👉 Your Next Action

**MOST IMPORTANT**: 
1. ✅ Review `inputs/elective_assignment.csv` for correctness
2. ❌ If incorrect, edit the CSV to fix teacher assignments
3. ✅ Then run: `python TT_gen.py`
4. ✅ Check output: `outputs/teacher_timetables.xlsx`

Let me know if the elective mappings need adjustment!
