import pandas as pd
import os

INPUT_DIR = 'inputs'
branches = {
    'CSE': ['elective.csv', 'elective_jan_apr_2026.csv'],
    'DSAI': ['elective_dsai_jan_apr_2026.csv', 'elective_jan_apr_2026.csv'],
    'ECE': ['elective_ece_jan_apr_2026.csv', 'elective_jan_apr_2026.csv'],
    'ALL': ['elective.csv', 'elective_jan_apr_2026.csv', 'elective_dsai_jan_apr_2026.csv', 'elective_ece_jan_apr_2026.csv']
}

for b, files in branches.items():
    frames = []
    for f in files:
        p = os.path.join(INPUT_DIR, f)
        if os.path.exists(p):
            frames.append(pd.read_csv(p))
    if not frames:
        print(b, 'no files')
        continue
    df = pd.concat(frames, ignore_index=True).fillna('')
    print(b, 'orig', len(df))
    if 'sem' in df.columns:
        df['sem_n'] = df['sem'].astype(str).str.extract('(\\d+)').astype(float)
        df = df[df['sem_n'] % 2 == 0]
    print(b, 'even', len(df))
    d2 = df.drop_duplicates(subset=['sem', 'electives', 'faculty', 'N'])
    print(b, 'unique', len(d2))
    dups = df[df.duplicated(subset=['sem', 'electives', 'faculty', 'N'], keep=False)]
    if not dups.empty:
        print('  dup sample:', dups.head(5).to_dict('records'))
    print('--')
