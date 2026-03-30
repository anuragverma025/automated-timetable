import pandas as pd
from openpyxl import Workbook

# Create CSE-focused exam course file for 2nd,4th,6th,8th year
wb = Workbook()

# 2nd year CSE
ws = wb.active
ws.title = '2nd Year CSE'
ws.append(['CS163', 'CS164', 'CS165', 'CS166', 'CS167'])
for i in range(2, 72):
    ws.append([f'CSE200{i:02d}', f'CSE200{i:02d}', f'CSE200{i:02d}', f'CSE200{i:02d}', f'CSE200{i:02d}'])

# 4th year CSE
ws = wb.create_sheet('4th Year CSE')
ws.append(['CS265', 'CS266', 'CS304', 'CS267', 'CS206', 'CS268'])
for i in range(2, 72):
    ws.append([f'CSE400{i:02d}', f'CSE400{i:02d}', f'CSE400{i:02d}', f'CSE400{i:02d}', f'CSE400{i:02d}', f'CSE400{i:02d}'])

# 6th year CSE
ws = wb.create_sheet('6th Year CSE')
ws.append(['CS350', 'CS351', 'CS352', 'CS353', 'CS354'])
for i in range(2, 72):
    ws.append([f'CSE600{i:02d}', f'CSE600{i:02d}', f'CSE600{i:02d}', f'CSE600{i:02d}', f'CSE600{i:02d}'])

# 8th year CSE
ws = wb.create_sheet('8th Year CSE')
ws.append(['CS499'])
for i in range(2, 42):
    ws.append([f'CSE800{i:02d}'])

wb.save('uploadsElectiveExam/courses_jan_apr_2026.xlsx')
print('Saved courses_jan_apr_2026.xlsx')
