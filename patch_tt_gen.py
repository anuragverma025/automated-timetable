#!/usr/bin/env python3
"""
Patch for TT_gen.py to:
1. Load electives from elective_assignment.csv with normalized names
2. Consolidate core + elective courses in single teacher workbook
3. Filter out merged teacher names (like "Dr. A & Dr. B")
4. Support multiple teachers per course
"""

import pandas as pd
import os

def create_patched_create_teacher_workbook():
    """
    Returns the patched function code for create_teacher_and_unscheduled_from_combined
    """
    
    patched_function = '''
def load_electives_from_mapping():
    """Load electives from elective_assignment.csv with normalized teacher names"""
    elective_mapping_path = os.path.join(INPUT_DIR, "elective_assignment.csv")
    
    if not os.path.exists(elective_mapping_path):
        return {}
    
    try:
        df = pd.read_csv(elective_mapping_path)
        elective_faculty_map = {}
        
        for _, row in df.iterrows():
            teacher = str(row.get('teacher', '')).strip()
            elective = str(row.get('elective_name', '')).strip()
            semester = str(row.get('semester', '')).strip()
            
            if teacher and elective:
                # Normalize teacher name
                teacher = normalize_teacher_name(teacher)
                elective_faculty_map.setdefault(teacher, []).append(f"{elective} ({semester})")
        
        return elective_faculty_map
    except Exception as e:
        print(f"Warning: Could not load electives from mapping: {e}")
        return {}

def normalize_teacher_name(name):
    """Normalize teacher name using the mapping"""
    if not name or str(name).strip().lower() in ['nan', 'none', 'faculty tbd']:
        return None
    
    name = str(name).strip()
    
    # Mapping from app.py
    TEACHER_NORMALIZATION = {
        'Dr. Abdul': 'Dr. Abdul Wahid',
        'Dr. Guha': 'Dr. Dibyajyoti Guha',
        'Dr. Anand B': 'Dr. Anand Barangi',
        'Dr. Chinmayananda A': 'Dr. Chinmayananda A',
        'Dr. Jibitesh Mishra': 'Dr. Jibitesh Mishra',
        'Dr. Kadam': 'Dr. Kadam Sameer Hari',
        'Dr. Kamalakannan': 'Dr. Kamalakannan J',
        'Dr. Kamalakannan J': 'Dr. Kamalakannan J',
        'Dr. Khaitan': 'Dr. Khaitan Jai Kumar',
        'Prof. Kshitij Jadhav': 'Prof. Kshitij Jadhav',
        'Dr. Kumar': 'Dr. Kumar Prerit',
        'Dr. Lokesh Kumar Reddy': 'Dr. Lokesh Kumar Reddy',
        'Dr. Mangalore': 'Dr. Mangalore Rajesh',
        'Dr. Muthusankar': 'Dr. Muthusankar Eswaran',
        'Dr. Muthusankar Eswaran': 'Dr. Muthusankar Eswaran',
        'Dr. Nataraj': 'Dr. Nataraj',
        'Dr. Nataraj R': 'Dr. Nataraj',
        'Dr. Nayak': 'Dr. Nayak Ashok Kumar',
        'Dr. Pankaj': 'Dr. Pankaj Kumar',
        'Dr. Pankaj Kumar': 'Dr. Pankaj Kumar',
        'Dr. Pavan': 'Dr. Pavan Kumar',
        'Dr. Pavan Kumar': 'Dr. Pavan Kumar',
        'Dr. Pramod Yelmavd': 'Dr. Pramod Yelmavad',
        'Dr. Pramod Yelmavad': 'Dr. Pramod Yelmavad',
        'Dr. Rajendra': 'Dr. Rajendra Hegadi',
        'Dr. Rajendra H': 'Dr. Rajendra Hegadi',
        'Dr. Rajendra Hegadi': 'Dr. Rajendra Hegadi',
        'Dr. Ramesh': 'Dr. Ramesh Athe',
        'Dr. Ramesh Athe': 'Dr. Ramesh Athe',
        'Dr. Rajesh': 'Dr. Rajesh Kumar',
        'Dr. Rajesh Kumar': 'Dr. Rajesh Kumar',
        'Dr. Sandesh': 'Dr. Sandesh P',
        'Dr. Sandesh P': 'Dr. Sandesh P',
        'Dr. Shirshendu': 'Dr. Shirshendu Layek',
        'Dr. Shirshendu Layek': 'Dr. Shirshendu Layek',
        'Dr. Sibasankar': 'Dr. Sibasankar Padhy',
        'Dr. Sibasankar Padhy': 'Dr. Sibasankar Padhy',
        'Dr. Siddharth': 'Dr. Siddharth R',
        'Dr. Siddharth R': 'Dr. Siddharth R',
        'Dr. Sundar': 'Dr. Sundar N',
        'Dr. Sunil': 'Dr. Sunil CK',
        'Dr. Sunil CK': 'Dr. Sunil CK',
        'Dr. Sunil P V': 'Dr. Sunil P V',
        'Dr. Sunil P': 'Dr. Sunil P V',
        'Dr. Swagatika': 'Dr. Swagatika Sahoo',
        'Dr. Swagatika Sahoo': 'Dr. Swagatika Sahoo',
        'Dr. Utkarsh': 'Dr. Utkarsh Khaire',
        'Dr. Utkarsh Khaire': 'Dr. Utkarsh Khaire',
        'Prof. Arulalan': 'Prof. Arulalan Rajan',
        'Prof. Arulalan Rajan': 'Prof. Arulalan Rajan',
        'Prof. S R M': 'Prof. S R M Prasanna',
        'Prof. S R M Prasanna': 'Prof. S R M Prasanna',
        'Dr. Animesh': 'Dr. Animesh Chaturvedi',
        'Dr. Animesh Chaturvedi': 'Dr. Animesh Chaturvedi',
        'Dr. Deepak': 'Dr. Deepak KT',
        'Dr. Deepak KT': 'Dr. Deepak KT',
        'Dr. Dibyajyoti': 'Dr. Dibyajyoti Guha',
        'Dr. Dibyajyoti Guha': 'Dr. Dibyajyoti Guha',
        'Dr. Girish': 'Dr. Girish Revadigar',
        'Dr. Girish Revadigar': 'Dr. Girish Revadigar',
        'Dr. Vivek': 'Dr. Vivek',
        'Dr. Sruthi': 'Dr. Sruthi',
        'Dr. Manjunath': 'Dr. Manjunath',
        'Dr. Jagadeesha': 'Dr. Jagadeesha R Bhat',
        'Dr. Jagadeesha R Bhat': 'Dr. Jagadeesha R Bhat',
    }
    
    # Direct match
    if name in TEACHER_NORMALIZATION:
        return TEACHER_NORMALIZATION[name]
    
    # Try to find partial match
    for key, value in TEACHER_NORMALIZATION.items():
        if key.lower() in name.lower() or name.lower() in value.lower():
            return value
    
    return name

def is_merged_teacher_name(name):
    """Check if a name contains merged faculty (e.g., 'Dr. A & Dr. B')"""
    merged_indicators = [' & ', ' and ', ' / ', ',']
    return any(indicator in str(name) for indicator in merged_indicators)

def split_and_normalize_faculty(faculty_str):
    """Split merged faculty names and normalize each one"""
    if not faculty_str:
        return []
    
    # Remove outer quotes if present
    name = str(faculty_str).strip('"\'')
    
    # Split on common separators
    teachers = []
    for sep in [' & ', ' and ', ' / ', ',']:
        if sep in name:
            teachers = [t.strip() for t in name.split(sep) if t.strip()]
            break
    
    if not teachers:
        teachers = [name]
    
    # Normalize each teacher name
    normalized = []
    for teacher in teachers:
        t = teacher.strip()
        if t and t.lower() not in ['nan', 'none', 'faculty tbd', '']:
            normalized_t = normalize_teacher_name(t)
            if normalized_t:
                normalized.append(normalized_t)
    
    return normalized
    '''
    
    return patched_function

print("Patch functions created successfully.")
print("These functions should be added to TT_gen.py before the create_teacher_and_unscheduled_from_combined function.")
