import csv
from bs4 import BeautifulSoup
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time


# Path lengkap ke chromedriver.exe di komputer Anda
path_chromedriver = '/chrome-win64/chrome.exe'

# URL website
url = 'https://infopemilu.kpu.go.id/Pemilu/Dct_dprd'

# Inisialisasi options untuk menyertakan path ke chromedriver
chrome_options = webdriver.ChromeOptions()
chrome_options.add_argument(f"executable_path={path_chromedriver}")

# Inisialisasi WebDriver dengan options
driver = webdriver.Chrome(options=chrome_options)

# Buka URL
driver.get(url)

# Menunggu hingga elemen <select> muncul
select_element = WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.ID, 'filterDapil')))
select = Select(select_element)

# Mendapatkan semua opsi dari elemen <select>
all_options = select.options

# Inisialisasi list untuk menyimpan data
options_list = []

# Iterasi melalui semua opsi dan tambahkan teksnya ke dalam list
for option in all_options:
    options_list.append(option.text)

# Menyimpan opsi ke dalam file teks
txt_filename = 'select_options.txt'
with open(txt_filename, 'w', encoding='utf-8') as txt_file:
    for option_text in options_list:
        txt_file.write(option_text + '\n')

print(f"Opsi telah disimpan dalam {txt_filename}")

# Menutup WebDriver
driver.quit()