import pyqrcode
import os, shutil

title = input('QR File name: ')
qr_data = input('Input URL for QR date: ')

file_name_svg = title + '.svg'
file_name_png = title + '.png'

url = pyqrcode.create(qr_data)
url.svg(file_name_svg, scale=10)
url.png(file_name_png, scale=10)

os.mkdir(directory)

shutil.move(file_name_png, title)
shutil.move(file_name_svg, title)