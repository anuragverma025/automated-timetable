import sys
sys.path.append('.')
import TT_gen
import traceback

try:
    result = TT_gen.generate_all_timetables()
    print('Success:', result)
except Exception as e:
    print('Error:', e)
    traceback.print_exc()