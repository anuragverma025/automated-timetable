import pandas as pd
import os

INPUT_DIR = 'inputs'
ELECTIVE_CSV = 'elective.csv'

path = os.path.join(INPUT_DIR, ELECTIVE_CSV)
if not os.path.exists(path):
    print(f"Missing required file: {ELECTIVE_CSV}")
    raise SystemExit(1)

# Validate canonical elective dataset

df = pd.read_csv(path).fillna('')
print('orig', len(df))
if 'sem' in df.columns:
    df['sem_n'] = df['sem'].astype(str).str.extract('(\d+)').astype(float)
    df = df[df['sem_n'] % 2 == 0]
print('even', len(df))
d2 = df.drop_duplicates(subset=['sem', 'electives', 'faculty', 'N'])
print('unique', len(d2))
dups = df[df.duplicated(subset=['sem', 'electives', 'faculty', 'N'], keep=False)]
if not dups.empty:
    print('dup sample:', dups.head(5).to_dict('records'))
print('--')
