from bs4 import BeautifulSoup
import requests # requesting specific info from a website
import re


# -------- Inspecting Web Page and Using Requests -------- #
URL = "https://www.malware-traffic-analysis.net/training-exercises.html"
page = requests.get(URL).text
prefix = "https://www.malware-traffic-analysis.net/"
#patterns = ["\\[[a-zA-Z]\\s[a-zA-Z]+=".*".*[a-zA-Z]+/".*""[0-9]{4}-[0-9]{2}-[0-9]{2}<<[a-zA-Z]>""]

soup = BeautifulSoup(page, 'html.parser')
#soup.find_all('document').extract()

d_container = soup.select('.content')

pDates = []
pTitles = []
links = []
check_year = []
yr = []
cleanDates = []

def remove_all(list_obj, values):
	for v in values:
		while v in list_obj:
			pDates.rem

for d in d_container:
	#tContainer = soup.select('main_menu')
	post_title = soup.find_all('a', href=True, class_ = 'main_menu')
	post_date = soup.find_all('a', href=True, class_ = 'list_header')
	
	for t in post_title:
		pTitles.append(t.next_element)
		links.append(t['href'])
		#
		#pDates.append(post_date)
		#post_title = soup.find('a', href=True, class_ = 'main_menu')
		#pTitles.append(t['href'])
	for k in post_date:	
		pDates.append(k.next_element)
		yr.append(pDates[:3])
		
	i = 0
	j = 0
	l = 0
		
	while (i < len(pTitles) and j < len(pDates) and l < len(links)):
		#print("Exercise Title: ", pTitles[i])
		#print("Posted: ", pDates[j])
		print(f"Link: {prefix}{links[l]} ")
		i += 1
		j += 1
		l += 1	
		
	#def remove_all(list_obj, values)
	
	check_date =[2022, 2021]
	res = True
	
	for idx, ele in enumerate(pDates):
		
		if pDates[idx] != ele in check_date:
			res = False
			break
	
	print(str(pDates))
	#$print(str(res))
		#for pDates, pTitles in zip(pDates, pTitles):
			#print("posted on: {}. {}".format(pDates, pTitles))
	#for i in range(len(pTitles)):
		#print(pTitles)
		#print(i['href'].next_element)








