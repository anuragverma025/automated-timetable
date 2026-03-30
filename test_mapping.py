import sys
sys.path.append('.')
from TT_gen import load_electives_from_mapping
result = load_electives_from_mapping()
print('Result:', result)