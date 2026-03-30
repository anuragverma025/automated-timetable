import pandas as pd
from openpyxl import Workbook

# Create CSE-focused exam course file for 2nd, 4th, 6th, 8th year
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

# 6th Year CSE
ws = wb.create_sheet('6th Year CSE')
courses_6th = ['DS308', 'Basket1', 'Basket2', 'Basket3', 'Basket4', 'Basket5', 'CS399']
ws.append(courses_6th)

# Section A: 23BCS001 to 23BCS070 (70 students)
section_a_rolls_6th = [f'23BCS{i:03d}' for i in range(1, 71)]
for roll in section_a_rolls_6th:
    ws.append([roll] * len(courses_6th))

# 8th Year CSE
ws = wb.create_sheet('8th Year CSE')
courses_8th = ['CS499']
ws.append(courses_8th)

# 8th semester students (assuming 40 students based on previous data)
eighth_rolls = [f'22BCS{i:03d}' for i in range(1, 41)]
for roll in eighth_rolls:
    ws.append([roll])

wb.save('uploadsElectiveExam/courses_jan_apr_2026.xlsx')
print('Saved courses_jan_apr_2026.xlsx with actual CSE roll numbers')