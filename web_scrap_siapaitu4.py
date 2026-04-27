import csv
from bs4 import BeautifulSoup
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from selenium.common.exceptions import TimeoutException, NoSuchElementException
import time
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.keys import Keys
# Path lengkap ke chromedriver.exe di komputer Anda

import pandas as pd


# Iterasi melalui semua opsi (mulai dari indeks 1) dan tambahkan teksnya ke dalam list
def main():
    path_chromedriver = '/chrome-win64/chrome.exe'

    # URL website
    url = 'https://infopemilu.kpu.go.id/Pemilu/Dct_dpr'

    # Inisialisasi options untuk menyertakan path ke chromedriver
    chrome_options = webdriver.ChromeOptions()
    chrome_options.add_argument(f"executable_path={path_chromedriver}")

    # Inisialisasi WebDriver dengan options
    driver = webdriver.Chrome(options=chrome_options)

    # Buka URL
    driver.get(url)

    # Menunggu hingga elemen <select> muncul
    select_element = WebDriverWait(driver, 100).until(EC.presence_of_element_located((By.ID, 'filterDapil')))
    select = Select(select_element)

    # Mendapatkan semua opsi dari elemen <select>
    all_options = select.options

    # Inisialisasi list untuk menyimpan data
    options_list = []   
    for option_index in range(3, len(all_options)):
        i=0
        select.select_by_index(option_index)    
        # Simpan nilai opsi yang dipilih sebelum kembali
        time.sleep(20)
        select_element = WebDriverWait(driver, 100).until(EC.presence_of_element_located((By.ID, 'filterDapil')))
        select = Select(select_element)
        selected_option_before_back = select.first_selected_option.text


        option_text = selected_option_before_back
        

        print(f"======================= {option_text} ({option_index})======================================")

        profil_forms = []


        profil_form = WebDriverWait(driver, 100).until(
            EC.presence_of_all_elements_located((By.XPATH, '//form[@action="Dct_dpr/profile" and @method="post" and @enctype="multipart/form-data"]'))
        )
        profil_forms = WebDriverWait(driver, 10).until(
            EC.presence_of_all_elements_located((By.XPATH, '//tr[contains(@class, "odd") or contains(@class, "even")]'))
        )


        jumlah_profil_forms = len(profil_forms)
        print(f"Jumlah data dalam profil_forms: {jumlah_profil_forms}")
        


if __name__ == "__main__":
    main()


# Menutup WebDriver
# driver.quit()

