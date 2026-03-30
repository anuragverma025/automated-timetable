#!/usr/bin/env python3
"""Verify elective mapping and summarize"""

import pandas as pd
import os

try:
    df = pd.read_csv('inputs/elective_assignment.csv')
    print('✓ Elective mapping loaded successfully')
    print(f'  Total rows: {len(df)}')
    print(f'  Branches: {df["branch"].unique().tolist()}')
    print(f'  Semesters: {sorted(df["semester"].unique().tolist())}')
    print(f'  Unique teachers: {df["teacher"].nunique()}')
    
    print('\nElectives per semester:')
    for sem in sorted(df["semester"].unique()):
        count = len(df[df["semester"] == sem])
        print(f'  {sem}: {count} electives')
    
    print('\nElectives per branch:')
    for branch in sorted(df["branch"].unique()):
        count = len(df[df["branch"] == branch])
        print(f'  {branch}: {count} electives')
    
    print('\nTop teachers by elective count:')
    top_teachers = df['teacher'].value_counts().head(10)
    for teacher, count in top_teachers.items():
        print(f'  {teacher}: {count} electives')
    
    print('\nSample data (first 10 rows):')
    print(df.head(10).to_string(index=False))
    
except Exception as e:
    print(f'✗ Error loading elective mapping: {e}')
    import traceback
    traceback.print_exc()
