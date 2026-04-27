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
import os
from urllib.parse import urlparse
import requests
from selenium.common.exceptions import StaleElementReferenceException
import traceback





# Path lengkap ke chromedriver.exe di komputer Anda
path_chromedriver = '../chrome-win64/chrome.exe'

# URL website
url = 'https://infopemilu.kpu.go.id/Pemilu/Dct_dpr'

# Inisialisasi options untuk menyertakan path ke chromedriver
chrome_options = webdriver.ChromeOptions()
chrome_options.add_argument(f"executable_path={path_chromedriver}")
driver = webdriver.Chrome(options=chrome_options)

# Buka URL
driver.get(url)
start_index = int(input("Masukkan nilai awal indeks: "))
# Menunggu hingga elemen <select> muncul
select_element = WebDriverWait(driver, 1000).until(EC.presence_of_element_located((By.ID, 'filterDapil')))
select = Select(select_element)

# Mendapatkan semua opsi dari elemen <select>
all_options = select.options

# Inisialisasi list untuk menyimpan data
options_list = []   


# Iterasi melalui semua opsi (mulai dari indeks 1) dan tambahkan teksnya ke dalam list
for option_index in range(start_index, len(all_options)):


    length_dropdown = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.NAME, 'tbl_ms_nasional_length'))  # Ganti NAME dengan atribut yang sesuai
    )

    driver.execute_script("var option = document.createElement('option'); option.value = '300'; option.text = '300'; arguments[0].add(option);", length_dropdown)

    # Klik opsi "200"
    option_300 = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.XPATH, '//select[@name="tbl_ms_nasional_length"]//option[@value="300"]'))  # Sesuaikan dengan XPath yang sesuai
    )

    option_300.click()


    html_content = ""
    html_line = ""
    html_image = ""
    # option = all_options[option_index]
    select.select_by_index(option_index)
    # Simpan nilai opsi yang dipilih sebelum kembali
    select_element = WebDriverWait(driver, 1000).until(EC.presence_of_element_located((By.ID, 'filterDapil')))
    select = Select(select_element)
    selected_option_before_back = select.first_selected_option.text

    

    # Dapatkan teks dari opsi
    # option_text = all_options[option_index].text.strip()
    option_text = selected_option_before_back


    print(f"======================= {option_text} ({option_index})======================================")

        
    wait_table=WebDriverWait(driver, 100).until(EC.presence_of_element_located((By.CLASS_NAME, 'dataTable')))
    if wait_table:
        print(f"table sudah terload sempurna")   

    html = driver.page_source
    
    # Menggunakan BeautifulSoup untuk mengekstrak data dari HTML
    soup = BeautifulSoup(html, 'html.parser')

    skip_button_xpath = '//a[@href="#" and @class="btn btn-danger"]'

    # XPath untuk form dengan tombol PROFIL
    profil_form_xpath = '//form[@action="Dct_dpr/profile" and @method="post" and @enctype="multipart/form-data" and .//input[@type="submit" and @style="font-size:10px;" and contains(@class, "btn-secondary") and @value="PROFIL"]]'

    time.sleep(20)
    
    profil_forms = WebDriverWait(driver, 105).until(
        EC.presence_of_all_elements_located((By.XPATH, '//tr[contains(@class, "odd") or contains(@class, "even")]'))
    )

    # Setelah pesannya hilang, lanjutkan dengan proses selanjutnya

    total_card = len(profil_forms)

    # while total_card == 1:
    #     print("Hanya 1 card ditemukan. Akan mengulang proses...")
    #     # Tunggu 5 detik sebelum mengulang
    #     driver.refresh()  # Refresh halaman
    #     time.sleep(15)  
    #     select = Select(select_element)


    print(f"Jumlah card ada: {total_card}")

    for index, tr_element in enumerate(profil_forms):
        

        try:
            img_url = WebDriverWait(tr_element, 100).until(
                EC.presence_of_element_located((By.XPATH, './/td[4]//center//img'))
            ).get_attribute('src')
            
            nama_partai = WebDriverWait(tr_element, 100).until(
                EC.presence_of_element_located((By.XPATH, './/td[1]'))
            ).text.strip()

            dapil = WebDriverWait(tr_element, 100).until(
                EC.presence_of_element_located((By.XPATH, './/td[2]'))
            ).text.strip()

            nomor_urut = WebDriverWait(tr_element, 100).until(
                EC.presence_of_element_located((By.XPATH, './/td[3]'))
            ).text.strip()

            nama_calon = WebDriverWait(tr_element, 100).until(
                EC.presence_of_element_located((By.XPATH, './/td[5]'))
            ).text.strip()

            jenis_kelamin = WebDriverWait(tr_element, 100).until(
                EC.presence_of_element_located((By.XPATH, './/td[6]'))
            ).text.strip()

            daerah = WebDriverWait(tr_element, 100).until(
                EC.presence_of_element_located((By.XPATH, './/td[7]'))
            ).text.strip()
            
            selected_element = None 
            for td_index in range(8, 11):
                try:
                    form_element =  EC.presence_of_all_elements_located((By.XPATH, '//form[@action="Dct_dpr/profile" and @method="post" and @enctype="multipart/form-data"]'))
                    # Dapatkan tombol "PROFIL" dalam form

                    profil_button = form_element.find_element(By.XPATH, './/input[@type="submit" and @class="btn btn-secondary" ]')

                    profil_button.click()

                except NoSuchElementException:
                    try:
                        form_element = tr_element.find_element(By.XPATH, f'.//td[{td_index}]//form')
                        # Dapatkan tombol "PROFIL" dalam form
                        profil_button = form_element.find_element(By.XPATH, './/input[@type="submit" and @value="PROFIL"]')
                        profil_button.click()



                    except NoSuchElementException:
                        # Jika tidak ada button_element atau form_element di td-index tersebut, lanjut ke iterasi selanjutnya
                        continue


        except TimeoutException as e:
            img_url = "URL_NOT_FOUND"
            print(f"TimeoutException: Failed to retrieve data within the specified time.")
            print(f"Variable causing the issue: {e}")
            
            # Identify the variable that caused the timeout
            if 'jenis_kelamin' in str(e):
                print("Error occurred while retrieving data for 'jenis_kelamin'")
            elif 'daerah' in str(e):
                print("Error occurred while retrieving data for 'daerah'")
            elif 'nomor_urut' in str(e):
                print("Error occurred while retrieving data for 'nomor_urut'")
            elif 'img_url' in str(e):
                print("Error occurred while retrieving data for 'img_url'")
            elif 'nama_partai' in str(e):
                print("Error occurred while retrieving data for 'nama_partai'")
            elif 'dapil' in str(e):
                print("Error occurred while retrieving data for 'dapil'")
            elif 'nama_calon' in str(e):
                print("Error occurred while retrieving data for 'nama_calon'")
            else:
                print("Error occurred in an unspecified variable")
