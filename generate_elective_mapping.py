#!/usr/bin/env python3
"""
Generate elective-to-teacher mapping from raw elective CSV files
Normalizes teacher names and creates structured assignment file
"""

import pandas as pd
import os
from pathlib import Path

# Teacher name normalization mapping (from app.py)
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

def normalize_teacher_name(name):
    """Normalize teacher name using the mapping"""
    if pd.isna(name) or name.strip() == '':
        return 'Faculty TBD'
    
    name = name.strip()
    
    # Direct match
    if name in TEACHER_NORMALIZATION:
        return TEACHER_NORMALIZATION[name]
    
    # Try to find partial match
    for key, value in TEACHER_NORMALIZATION.items():
        if key.lower() in name.lower() or name.lower() in value.lower():
            return value
    
    # Return as-is if no match found
    return name

def parse_electives_csv(filepath, branch, semester_filter=None):
    """
    Parse raw electives CSV and return list of dicts with normalized data
    """
    data = []
    
    try:
        df = pd.read_csv(filepath, encoding='utf-8')
    except Exception as e:
        print(f"Error reading {filepath}: {e}")
        return data
    
    for idx, row in df.iterrows():
        sem = str(row['sem']).strip()
        electives_str = str(row['electives']).strip()
        faculty_str = str(row['faculty']).strip()
        
        # Parse electives (format: "Name:Count, Name:Count, ...")
        electives_list = []
        for elec in electives_str.split(','):
            elec = elec.strip()
            if ':' in elec:
                name, count = elec.rsplit(':', 1)
                electives_list.append({
                    'name': name.strip(),
                    'count': int(count.strip()) if count.strip().isdigit() else 0
                })
        
        # Parse faculty (format: "Dr. A, Dr. B, ...")
        faculty_list = []
        for faculty in faculty_str.split(','):
            faculty = faculty.strip()
            if faculty and faculty.lower() != 'faculty tbd':
                normalized = normalize_teacher_name(faculty)
                if normalized:
                    faculty_list.append(normalized)
        
        # If we have electives and faculty, create mapping (round-robin)
        if electives_list and faculty_list:
            for i, elec in enumerate(electives_list):
                teacher = faculty_list[i % len(faculty_list)]  # Round-robin assignment
                data.append({
                    'semester': sem,
                    'elective_name': elec['name'],
                    'teacher': teacher,
                    'students_count': elec['count'],
                    'branch': branch
                })
    
    return data

# Process DSAI branch
dsai_data = parse_electives_csv(
    'inputs/elective_dsai_jan_apr_2026.csv',
    'DSAI'
)

# Process ECE branch
ece_data = parse_electives_csv(
    'inputs/elective_ece_jan_apr_2026.csv',
    'ECE'
)

# Combine
all_data = dsai_data + ece_data

# Create DataFrame and save
if all_data:
    df = pd.DataFrame(all_data)
    df = df.sort_values(['branch', 'semester', 'elective_name']).reset_index(drop=True)
    
    # Save to CSV
    output_path = 'inputs/elective_assignment.csv'
    df.to_csv(output_path, index=False)
    print(f"✓ Created {output_path}")
    print(f"  Total electives: {len(df)}")
    print(f"  Branches: {', '.join(df['branch'].unique())}")
    print(f"  Semesters: {', '.join(df['semester'].unique())}")
    print(f"\nSample data:")
    print(df.head(10).to_string(index=False))
else:
    print("✗ No data extracted")
