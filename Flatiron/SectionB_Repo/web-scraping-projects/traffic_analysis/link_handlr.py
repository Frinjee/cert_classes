import re
from dateutil import parser


file = 'ref/initial_links.txt'
_tempList = []

with open(file, 'r') as f:
	while(f_line := f.readline().rstrip()):
		_tempList.append(f_line)

post_dates = []

for _ in _tempList:
	d_pattern = re.compile(r'([0-9]+(/[0-9]+)+)', re.IGNORECASE)
	_date = d_pattern.findall(_)
	post_dates.append(_date)

for _ in post_dates:
	#d_str = str(_)
	#d_parsed = parser.parse(d_str, fuzzy=True)
	print(_)
#print(post_dates[0])



'''
_date = parser.parse(f_line, fuzzy=True)
post_dates.append(_date)
'''
