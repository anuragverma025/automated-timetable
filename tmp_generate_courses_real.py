import pandas as pd
from openpyxl import Workbook

# Create CSE-focused exam course file for 2nd and 4th year
wb = Workbook()

# 2nd Year CSE
ws = wb.active
ws.title = '2nd Year CSE'
courses_2nd = ['Linear Algebra', 'Optimization', 'CS163', 'Computer architecture', 'Mathematical foundations of Computing', 'HSS Basket']
ws.append(courses_2nd)

# Section A: 25BCS001 to 25BCS107 (107 students)
section_a_rolls = [f'25BCS{i:03d}' for i in range(1, 108)]
for roll in section_a_rolls:
    ws.append([roll] * len(courses_2nd))

# 4th Year CSE
ws = wb.create_sheet('4th Year CSE')
courses_4th = ['CS265', 'CS266', 'CS304', 'CS267', 'CS206', 'HSS Basket']
ws.append(courses_4th)

# Section A: 24BCS001 to 24BCS084 (84 students)
section_a_rolls_4th = [f'24BCS{i:03d}' for i in range(1, 85)]
for roll in section_a_rolls_4th:
    ws.append([roll] * len(courses_4th))

wb.save('uploadsElectiveExam/courses_jan_apr_2026.xlsx')
print('Saved courses_jan_apr_2026.xlsx with actual roll numbers')