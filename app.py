from flask import Flask, render_template, request, jsonify, send_file, send_from_directory
import os
import json
import pandas as pd
import zipfile
from io import BytesIO
from datetime import time
import traceback
import importlib
import sys
import re

# Teacher name normalization mapping to handle variations
TEACHER_NORMALIZATION = {
    'Dr. Abdul': 'Dr. Abdul Wahid',
    'Dr. Guha': 'Dr. Dibyajyoti Guha',
    'Dr. Anand B': 'Dr. Anand Barangi',
    'Dr. Chinmayananda A': 'Dr. Chinmayananda A',
    'Dr. Kadam': 'Dr. Kadam Sameer Hari',
    'Dr. Kumar': 'Dr. Kumar Prerit',
    'Dr. Muthusankar': 'Dr. Muthusankar Eswaran',
    'Dr. Muthusankar Eswaran': 'Dr. Muthusankar Eswaran',
    'Dr. Nataraj': 'Dr. Nataraj',
    'Dr. Nataraj R': 'Dr. Nataraj',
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
}

def normalize_teacher_name(name):
    """Normalize teacher names to remove duplicates"""
    if not name or str(name).strip().lower() in ['nan', 'none', 'faculty tbd', '']:
        return None
    name = str(name).strip()
    normalized = TEACHER_NORMALIZATION.get(name, name)
    # Try partial match
    for key, value in TEACHER_NORMALIZATION.items():
        if key.lower() in name.lower() or (name.lower() in value.lower() and len(name) > 5):
            normalized = value
            break
    return normalized

def split_and_normalize_faculty(faculty_str):
    """Split merged faculty names and normalize each one"""
    if not faculty_str:
        return []
    
    name = str(faculty_str).strip()
    teachers = []
    
    # Split on common separators
    for sep in [' & ', ' and ', ' / ', ',']:
        if sep in name:
            teachers = [t.strip() for t in name.split(sep) if t.strip()]
            break
    
    if not teachers:
        teachers = [name]
    
    # Normalize and filter
    normalized = []
    for teacher in teachers:
        t = teacher.strip()
        if t and t.lower() not in ['nan', 'none', 'faculty tbd', '']:
            norm_t = normalize_teacher_name(t)
            if norm_t and norm_t not in normalized:
                normalized.append(norm_t)
    
    return normalized

app = Flask(__name__)
app.config['MAX_CONTENT_LENGTH'] = 50 * 1024 * 1024  # 50MB max file size

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
INPUT_DIR = os.path.join(BASE_DIR, "inputs")
OUTPUT_DIR = os.path.join(BASE_DIR, "outputs")
CONFIG_PATH = os.path.join(BASE_DIR, "config.json")

# Ensure directories exist
os.makedirs(INPUT_DIR, exist_ok=True)
os.makedirs(OUTPUT_DIR, exist_ok=True)

# Default time slots
DEFAULT_TIME_SLOTS = [
    ["07:30", "09:00"],
    ["09:00", "09:30"],
    ["09:30", "10:00"],
    ["10:00", "10:30"],
    ["10:30", "10:45"],
    ["10:45", "11:00"],
    ["11:00", "11:30"],
    ["11:30", "12:00"],
    ["12:00", "12:15"],
    ["12:15", "12:30"],
    ["12:30", "13:15"],
    ["13:15", "13:30"],
    ["13:30", "14:00"],
    ["14:00", "14:30"],
    ["14:30", "15:00"],
    ["15:00", "15:30"],
    ["15:30", "15:40"],
    ["15:40", "16:00"],
    ["16:00", "16:30"],
    ["16:30", "17:00"],
    ["17:00", "17:30"],
    ["17:30", "18:00"],
    ["18:00", "18:30"],
    ["18:30", "23:59"]
]

# Load or create config
def load_config():
    if os.path.exists(CONFIG_PATH):
        with open(CONFIG_PATH, 'r') as f:
            return json.load(f)
    return {
        "days": ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday'],
        "LECTURE_MIN": 90,
        "LAB_MIN": 120,
        "TUTORIAL_MIN": 60,
        "SELF_STUDY_MIN": 60,
        "MORNING_BREAK_START": "10:30",
        "MORNING_BREAK_END": "10:45",
        "LUNCH_BREAK_START": "13:00",
        "LUNCH_BREAK_END": "13:45",
        "LECTURE_TUTORIAL_BREAK_START": "15:30",
        "LECTURE_TUTORIAL_BREAK_END": "15:40",
        "TIME_SLOTS": DEFAULT_TIME_SLOTS,
        "USE_CUSTOM_SLOTS": False
    }

def save_config(config):
    with open(CONFIG_PATH, 'w') as f:
        json.dump(config, f, indent=4)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/courses')
def get_courses():
    """Get all courses from combined files"""
    try:
        branch = request.args.get('branch', 'All').strip().upper()

        csv_candidates = [
            os.path.join(INPUT_DIR, 'combined.csv'),
            os.path.join(INPUT_DIR, 'combined_jan_apr_2026.csv'),
            os.path.join(INPUT_DIR, 'combined_dsai_jan_apr_2026.csv'),
            os.path.join(INPUT_DIR, 'combined_ece_jan_apr_2026.csv'),
        ]

        dfs = []
        for csv_path in csv_candidates:
            if os.path.exists(csv_path):
                dfs.append(pd.read_csv(csv_path))

        if not dfs:
            return jsonify({'error': 'No combined CSV found'}), 404

        df = pd.concat(dfs, ignore_index=True)
        df = df.fillna('')

        # FIXED: Removed redundant .str call that caused the error
        if branch != 'ALL':
            df = df[df['Department'].astype(str).str.upper().str.strip() == branch]

        if 'Semester' in df.columns:
            df['semester_numeric'] = pd.to_numeric(df['Semester'], errors='coerce')
            df = df[df['semester_numeric'] % 2 == 0]
            df = df.drop(columns=['semester_numeric'])

        df = df.where(pd.notna(df), None)
        courses = df.to_dict('records')

        grouped = {}
        for course in courses:
            dept = course.get('Department', 'Unknown')
            sem = course.get('Semester', 'Unknown')
            key = f"{dept} - Semester {sem}"
            if key not in grouped:
                grouped[key] = []
            clean_course = {k: (v if v is not None else '') for k, v in course.items()}
            grouped[key].append(clean_course)

        return jsonify({'courses': grouped})
    except Exception as e:
        traceback.print_exc()
        return jsonify({'error': str(e)}), 500

@app.route('/api/electives')
def get_electives():
    """Get electives from branch or master elective file"""
    try:
        branch = request.args.get('branch', 'All').strip().upper()

        def read_csv_safe(path):
            if os.path.exists(path):
                return pd.read_csv(path)
            return None

        elective_files_by_branch = {
            'CSE': [
                os.path.join(INPUT_DIR, 'elective.csv'),
                os.path.join(INPUT_DIR, 'elective_jan_apr_2026.csv'),
            ],
            'DSAI': [
                os.path.join(INPUT_DIR, 'elective_dsai_jan_apr_2026.csv'),
                os.path.join(INPUT_DIR, 'elective_jan_apr_2026.csv'),
            ],
            'ECE': [
                os.path.join(INPUT_DIR, 'elective_ece_jan_apr_2026.csv'),
                os.path.join(INPUT_DIR, 'elective_jan_apr_2026.csv'),
            ],
            'ALL': [
                os.path.join(INPUT_DIR, 'elective.csv'),
                os.path.join(INPUT_DIR, 'elective_jan_apr_2026.csv'),
                os.path.join(INPUT_DIR, 'elective_dsai_jan_apr_2026.csv'),
                os.path.join(INPUT_DIR, 'elective_ece_jan_apr_2026.csv'),
            ]
        }

        files_to_load = elective_files_by_branch.get(branch, elective_files_by_branch['ALL'])

        frames = []
        for fpath in files_to_load:
            df2 = read_csv_safe(fpath)
            if df2 is not None:
                frames.append(df2)

        if not frames:
            return jsonify({'error': 'No electives file found'}), 404

        df = pd.concat(frames, ignore_index=True)

        if 'sem' in df.columns:
            df['sem_numeric'] = df['sem'].astype(str).str.extract(r'(\d+)').astype(float)
            df = df[df['sem_numeric'] % 2 == 0]
            df = df.drop(columns=['sem_numeric'])

        df = df.fillna('')
        df = df.drop_duplicates(subset=['electives'], keep='first')
        df = df.where(pd.notna(df), None)
        
        elective_list = []
        seen_courses = set()
        
        for _, row in df.iterrows():
            sem = row.get('sem', '')
            electives_str = str(row.get('electives', ''))
            faculty_str = str(row.get('faculty', ''))
            n_val = row.get('N', '')
            
            courses = [c.strip() for c in electives_str.split(',') if c.strip()]
            faculty_names = split_and_normalize_faculty(faculty_str)

            for idx, course in enumerate(courses):
                course_match = re.match(r'^([^:]+)(?::\d+)?$', course.strip())
                if not course_match:
                    continue

                course_name = course_match.group(1).strip()
                if not course_name:
                    continue

                teacher_name = 'TBD'
                if faculty_names:
                    teacher_name = faculty_names[idx % len(faculty_names)]

                key = f"{course_name}|{teacher_name}"
                if key in seen_courses:
                    continue
                seen_courses.add(key)

                elective_list.append({
                    'sem': sem,
                    'elective_name': course_name,
                    'faculty': teacher_name,
                    'count': n_val
                })
        
        return jsonify({'electives': elective_list})
    except Exception as e:
        traceback.print_exc()
        return jsonify({'error': str(e)}), 500

@app.route('/api/config', methods=['GET', 'POST'])
def handle_config():
    if request.method == 'GET':
        config = load_config()
        return jsonify(config)
    else:
        try:
            data = request.json
            config = load_config()
            
            # Update values
            for key in ['LECTURE_MIN', 'LAB_MIN', 'TUTORIAL_MIN', 'SELF_STUDY_MIN']:
                if key in data:
                    config[key] = int(data[key])
            
            for key in ['MORNING_BREAK_START', 'MORNING_BREAK_END', 'LUNCH_BREAK_START', 'LUNCH_BREAK_END', 'LECTURE_TUTORIAL_BREAK_START', 'LECTURE_TUTORIAL_BREAK_END']:
                if key in data:
                    config[key] = data[key]
            
            if 'TIME_SLOTS' in data:
                config['TIME_SLOTS'] = data['TIME_SLOTS']
            if 'USE_CUSTOM_SLOTS' in data:
                config['USE_CUSTOM_SLOTS'] = bool(data['USE_CUSTOM_SLOTS'])
            
            save_config(config)
            return jsonify({'success': True, 'config': config})
        except Exception as e:
            return jsonify({'error': str(e)}), 500

@app.route('/api/generate', methods=['POST'])
def generate_timetable():
    try:
        if 'TT_gen' in sys.modules:
            importlib.reload(sys.modules['TT_gen'])
        
        import TT_gen
        TT_gen.generate_all_timetables()
        return jsonify({'success': True, 'message': 'Timetables generated successfully'})
    except Exception as e:
        traceback.print_exc()
        return jsonify({'error': str(e)}), 500

@app.route('/api/outputs')
def list_outputs():
    try:
        files = []
        if os.path.exists(OUTPUT_DIR):
            for filename in os.listdir(OUTPUT_DIR):
                filepath = os.path.join(OUTPUT_DIR, filename)
                if os.path.isfile(filepath):
                    size = os.path.getsize(filepath)
                    files.append({
                        'name': filename,
                        'size': f"{size / 1024:.2f} KB"
                    })
        return jsonify({'files': files})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/download/<filename>')
def download_file(filename):
    return send_from_directory(OUTPUT_DIR, filename, as_attachment=True)

@app.route('/api/download/all')
def download_all():
    try:
        memory_file = BytesIO()
        with zipfile.ZipFile(memory_file, 'w', zipfile.ZIP_DEFLATED) as zf:
            for filename in os.listdir(OUTPUT_DIR):
                filepath = os.path.join(OUTPUT_DIR, filename)
                if os.path.isfile(filepath):
                    zf.write(filepath, filename)
        
        memory_file.seek(0)
        return send_file(
            memory_file,
            mimetype='application/zip',
            as_attachment=True,
            download_name='timetable_outputs.zip'
        )
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/teachers')
def get_teachers():
    try:
        branch = request.args.get('branch', 'All').strip().upper()
        teacher_mapping = {}

        course_files = [
            os.path.join(INPUT_DIR, 'combined.csv'),
            os.path.join(INPUT_DIR, 'combined_jan_apr_2026.csv'),
            os.path.join(INPUT_DIR, 'combined_dsai_jan_apr_2026.csv'),
            os.path.join(INPUT_DIR, 'combined_ece_jan_apr_2026.csv'),
        ]

        for path in course_files:
            if not os.path.exists(path): continue
            df = pd.read_csv(path)
            for _, row in df.iterrows():
                dep = str(row.get('Department', '')).strip().upper()
                if branch != 'ALL' and dep != branch: continue

                sem_value = row.get('Semester', '')
                if pd.isna(sem_value) or str(sem_value).strip() == '': continue
                try:
                    match = re.search(r"(\d+)", str(sem_value))
                    sem_num = int(match.group(1)) if match else None
                except: continue
                
                if sem_num is None or sem_num % 2 != 0: continue

                faculty_raw = str(row.get('Faculty', '')).strip()
                for name in split_and_normalize_faculty(faculty_raw):
                    if name:
                        teacher_mapping.setdefault(name, set()).add(dep or 'Unknown')

        teachers = sorted([{'name': n, 'branches': sorted(list(b))} for n, b in teacher_mapping.items()], key=lambda x: x['name'])
        return jsonify({'teachers': teachers})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/download/teacher/<teacher_name>')
def download_teacher(teacher_name):
    try:
        from openpyxl import load_workbook, Workbook
        teacher_file = os.path.join(OUTPUT_DIR, 'teacher_timetables.xlsx')
        if not os.path.exists(teacher_file):
            return jsonify({'error': 'Teacher timetables not found'}), 404
        
        wb = load_workbook(teacher_file)
        if teacher_name not in wb.sheetnames:
            return jsonify({'error': 'Teacher not found'}), 404
        
        new_wb = Workbook()
        new_wb.remove(new_wb.active)
        source_sheet = wb[teacher_name]
        target_sheet = new_wb.create_sheet(teacher_name)
        
        from copy import copy
        for row in source_sheet.iter_rows():
            for cell in row:
                target_cell = target_sheet[cell.coordinate]
                target_cell.value = cell.value
                if cell.has_style:
                    target_cell.font = copy(cell.font)
                    target_cell.border = copy(cell.border)
                    target_cell.fill = copy(cell.fill)
                    target_cell.alignment = copy(cell.alignment)
        
        output = BytesIO()
        new_wb.save(output)
        output.seek(0)
        return send_file(output, mimetype='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet', as_attachment=True, download_name=f'{teacher_name}_timetable.xlsx')
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)