import random, time
from rich import print
from rich.console import Console
from rich.panel import Panel
from rich.progress import track

console = Console()


_ = console.input(Panel.fit('[green]Select an option: 1. Num Guesser[/]'))
selection = int(_)

def number_query():
	user_guess = console.input('pick a number between 1 and 10: ')
	user_guess = int(user_guess)
	ai_guess = list(range(1,10))
	correct_res = ('I got your number','Got eemmmmm')
	incorrect_res = ('No way I was wrong','No shot')

	if(user_guess > 0 and user_guess <= 10):
		#for _ in track(range(2), description='Hmmmmm thinking...'):
		#console.print('hmmmmmm thinking.......', style='blue')
		with console.status('Thinking...... hmmm', spinner='shark'):
			time.sleep(2)
			ai_return = ('Okay, is your number ' + str(random.choice(ai_guess)) + '?')
			console.print(ai_return, style='cyan')

		if(ai_guess == user_guess):
			time.sleep(1)
			console.print(random.choice(correct_res), style='green')
		else:
			time.sleep(1)
			console.print(random.choice(incorrect_res), style='red')
	else:
		console.print('Incorrect value entered')

if selection == 1:
	number_query()
else:
	print('no')
'''def math_prog():

	a = 0

	while a < 20:
		console.print(a)'''
