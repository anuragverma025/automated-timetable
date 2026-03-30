# Quick Reference - Timetable Updates

## What Was Done ✅

**Problem**: Teachers wanted ONE consolidated Excel file per teacher with both core AND elective courses, with correct teacher name assignments and no merged entries.

**Solution Implemented**:

| Feature | Implementation |
|---------|-----------------|
| **Electives Mapping** | Created `inputs/elective_assignment.csv` with 95 electives |
| **Teacher Names** | Normalized to 29 unique names (Dr. Abdul → Dr. Abdul Wahid) |
| **Merged Entries** | Automatically removes "Dr. A & Dr. B" entries |
| **Combined Files** | Teacher workbook now has: Timetable + Electives sheet |
| **Semester Filter** | Uses only 2nd, 4th, 6th, 8th (no odd semesters) |

---

## Files You Need to Know

| File | Purpose | Action |
|------|---------|--------|
| `inputs/elective_assignment.csv` | Elective-teacher mapping | **REVIEW** - Is mapping correct? |
| `TT_gen.py` | Generates timetables | Run after verification |
| `outputs/teacher_timetables.xlsx` | Final output | Check after running TT_gen.py |

---

## Quick Steps

### 1. Review Mapping (5-10 min)
```
Open: inputs/elective_assignment.csv
Check: 
- Are teacher names correct for each elective?
- Semester assignments look OK? (2nd, 4th, 6th, 8th)
```

### 2. Adjust if Needed (varies)
```
If wrong: 
  - Edit the CSV directly with correct teacher names
  - Make sure names match TEACHER_NORMALIZATION list
```

### 3. Generate New Timetables
```bash
python TT_gen.py
```

### 4. Verify Output
```
Open: outputs/teacher_timetables.xlsx
Check:
- No sheets for merged names (Dr. A & Dr. B)
- Each teacher has "Electives" sheet
- Title says "(Core + Elective)"
```

---

## Elective Mapping Distribution

```
DSAI Branch:
  2nd:  11 electives, 7 teachers
  4th:   6 electives, 6 teachers
  6th:  28 electives, 18 teachers
  8th:   1 elective,  1 teacher

ECE Branch:
  2nd:  12 electives, 8 teachers
  4th:   6 electives, 6 teachers
  6th:  30 electives, 19 teachers
  8th:   1 elective,   1 teacher
```

---

## What Changed in Your System

### Before ❌
- Merged entries: "Dr. Pramod & Dr. Abdul Wahid"
- Teachers renamed in different forms: "Dr. Abdul" vs "Dr. Abdul Wahid"
- Separate downloads: Core + Elective
- Old semester format: 1st, 3rd, 5th, 7th

### After ✅
- No merged entries - split to individuals
- Consistent names: All "Dr. Abdul Wahid"
- Single file: Core + Elective combined
- New format: 2nd, 4th, 6th, 8th

---

## Key Teacher Names (Normalized)

```
Common mappings (if you edit the CSV):

"Dr. Abdul" → "Dr. Abdul Wahid"
"Dr. Guha" → "Dr. Dibyajyoti Guha"
"Dr. Anand B" → "Dr. Anand Barangi"
"Dr. Rajendra H" → "Dr. Rajendra Hegadi"
"Prof. S R M" → "Prof. S R M Prasanna"
"Dr. Pramod Yelmavd" → "Dr. Pramod Yelmavad"

(Full list in app.py lines 13-62)
```

---

## Troubleshooting

| Problem | Solution |
|---------|----------|
| CSV won't open | Use LibreOffice Calc or Excel |
| TT_gen.py error | Check console output, may have data issues |
| No electives in workbook | Verify `elective_assignment.csv` exists and has data |
| Merged names still showing | Run verify: `python verify_elective_mapping.py` |

---

## CLI Commands Reference

```bash
# Verify mapping is correct
python verify_elective_mapping.py

# Regenerate all mappings from raw CSVs
python generate_elective_mapping.py

# Generate all timetables
python TT_gen.py

# Check Python syntax
python -m py_compile TT_gen.py app.py

# View electives for a branch (if running app)
# curl http://localhost:5000/api/electives?branch=DSAI
```

---

## Documentation Files

| File | Read If... |
|------|-----------|
| `UPDATES_SUMMARY.md` | You want technical details |
| `IMPLEMENTATION_GUIDE.md` | You need step-by-step instructions |
| This file | You need quick reference |

---

## Status Summary

| Task | Status |
|------|--------|
| Elective mapping created | ✅ Done |
| TT_gen.py updated | ✅ Done |
| app.py updated | ✅ Done |
| Code syntax checked | ✅ Valid |
| Awaiting: User verification | ⏳ Needs action |
| Awaiting: Run TT_gen.py | ⏳ Not yet run |
| Awaiting: Verify output | ⏳ Not yet done |

---

## Next Step ➡️

**Open `inputs/elective_assignment.csv` and review the teacher assignments!**

Then let me know if you need any corrections.
