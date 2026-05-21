from bs4 import BeautifulSoup
import collections
import re
import requests
from datetime import datetime




# ---------- URL Handling ------------ #
def set_URL_and_dictKV():
	global landing_years , key, val
	global _url
	
	landing_years = ""
	key = " "
	val = " "
	
	URL = "https://www.malware-traffic-analysis.net/training-exercises.html"
	_url = requests.get(URL).text
			
set_URL_and_dictKV()
		
def aggregate_dates():
	_sp = BeautifulSoup(_url, 'html.parser')
	_sel_cont = _sp.select('.content')
	_dates, _years, _temp, _yearf = [' ']*4
	post_titles, post_years, post_dates, post_ref_URL = ([]for _ in range(4))
	p_date = []
	
	
	def scrape_and_save_title():
		for _ in _sel_cont:
			_t = _sp.select('.main_menu')
		for _ in _t:
			post_titles.append(_.next_element)
			post_ref_URL.append(_['href'])
			
			_str = str(post_titles)
			
			_temp = _str
			


	post_titles.append(_temp)

					
	scrape_and_save_title()
	
	for _ in _sel_cont:
		_d = _sp.select('.list_header')
			
		for _ in _d:
			_holder = _sp.find_all('a', href=True, class_ = 'list_header')
			_str = _holder
			
			_dates = re.findall('[0-9]{4}-[0-9]{2}-[0-9]{2}', str(_str), re.I)
			_ = str(_dates)
			
			date_string = re.findall('[0-9]{4}-[0-9]{2}-[0-9]{2}', str(_), re.I)
			date_string = ' '.join(date_string)
			date_ = str(date_string)
			date_ = date_.split('\\s+')
			dset = set(date_)
			dset = sorted(dset, key = str, reverse = True)
			_x = list(dset)
			
		p_date.extend(date_)
			
		#print(_x[0])
	post_dates = _dates
	
	def trim_date_to_years():
		nonlocal post_dates, post_years
		nonlocal _years
		_str = post_dates
		_years = re.findall('[0-9]{4}', str(_str), re.I)
		_years = ' '.join(_years)
		
		_temp = re.split(r'\s+', _years)
		_lst = set(_temp)
		_lst = sorted(_lst, key = float, reverse = True)
		
		_s = int(max(_lst))
		_min = int(min(_lst))
		_max = (_s + 1)
		_c = 0
		_rList = [] 
		
		for _ in range(_min, _max):
			_c += 1
		_rList.extend(range(_min, _max))
		
	def form_title_and_years():
		nonlocal post_titles, post_dates
		key = post_titles
		val = post_dates
			
		_dict = dict(zip(val, key))
		#print(_dict)	
	form_title_and_years()
	
	def posted_date_info():
		nonlocal post_dates
		nonlocal post_titles
		
	posted_date_info()	

	trim_date_to_years()			

aggregate_dates()				
			
""" if dict(val) == post_date
		