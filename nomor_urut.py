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
    for option_index in range(66, len(all_options)):
        i=0
        select.select_by_index(option_index)    
        # Simpan nilai opsi yang dipilih sebelum kembali
        time.sleep(15)
        select_element = WebDriverWait(driver, 100).until(EC.presence_of_element_located((By.ID, 'filterDapil')))
        select = Select(select_element)
        selected_option_before_back = select.first_selected_option.text


        option_text = selected_option_before_back
        

        print(f"======================= {option_text} ({option_index})======================================")


        all_data = {
            'Nama Lengkap': [],
            'Jenis Kelamin': [],
            'Agama': [],
            'Partai':[],
            'No Urut':[],
            'Dapil':[]

        }




        # Tunggu hingga semua elemen profil_form tersedia
        all_data_list = []


        # Inisialisasi list calon_dpr_card
        calon_dpr_card = []
        profil_forms = []


        profil_forms = WebDriverWait(driver, 10).until(
            EC.presence_of_all_elements_located((By.XPATH, '//tr[contains(@class, "odd") or contains(@class, "even")]'))
        )


        jumlah_profil_forms = len(profil_forms)
        print(f"Jumlah data dalam profil_forms: {jumlah_profil_forms}")
        # Loop untuk setiap form
        for i in range(len(profil_forms)):
            # Dapatkan nilai id_calon_dpr dari elemen input
            options_list.append(option_index)

            try:
                # Dapatkan elemen-elemen terkait
                nama_calon_element = profil_forms[i].find_element(By.XPATH, './td[5]')
                dapil_element = profil_forms[i].find_element(By.XPATH, './td[2]')
                jk_element = profil_forms[i].find_element(By.XPATH, './td[6]')
                partai_element = profil_forms[i].find_element(By.XPATH, './td[1]')
                no_urut_element = profil_forms[i].find_element(By.XPATH, './td[3]')

                # Ambil nilai dari elemen-elemen tersebut
                nama_calon = nama_calon_element.text.strip().replace('Nama Calon: ', '')
                dapil = dapil_element.text.strip().replace('Dapil: ', '').replace('\n', '')
                jk = jk_element.text.strip().replace('Jenis Kelamin: ', '')
                partai = partai_element.text.strip().replace('Nama Partai: ', '')
                no_urut = no_urut_element.text.strip().replace('nomor urut', '')

                # Tambahkan data ke dalam calon_dpr_card
                calon_dpr_card.append({"Nama Calon": nama_calon, "Dapil": dapil, "Jenis Kelamin": jk, "Partai": partai,'No Urut':no_urut})

                all_data['Nama Lengkap'].append(calon_dpr_card[i]["Nama Calon"])     
                all_data['Jenis Kelamin'].append(calon_dpr_card[i]["Jenis Kelamin"])
                all_data['Partai'].append(calon_dpr_card[i]["Partai"])
                all_data['No Urut'].append(calon_dpr_card[i]["No Urut"])
                all_data['Dapil'].append(calon_dpr_card[i]["Dapil"])


            # Tangani jika elemen 'profil_button' tidak ditemukan
            except Exception as e:
                print(f"Elemen 'profil_button' tidak ditemukan di card {i}. Lanjutkan ke card berikutnya.{e}")

                # Dapatkan elemen-elemen terkait
                nama_calon_element = profil_forms[i].find_element(By.XPATH, './td[5]')
                dapil_element = profil_forms[i].find_element(By.XPATH, './td[2]')
                jk_element = profil_forms[i].find_element(By.XPATH, './td[6]')
                partai_element = profil_forms[i].find_element(By.XPATH, './td[1]')
                no_urut_element = profil_forms[i].find_element(By.XPATH, './td[3]')

                # Ambil nilai dari elemen-elemen tersebut
                nama_calon = nama_calon_element.text.strip().replace('Nama Calon: ', '')
                dapil = dapil_element.text.strip().replace('Dapil: ', '').replace('\n', '')
                jk = jk_element.text.strip().replace('Jenis Kelamin: ', '')
                partai = partai_element.text.strip().replace('Nama Partai: ', '')
                no_urut = no_urut_element.text.strip().replace('No Urut: ', '')
                

                # Tambahkan data dengan nilai default ke dalam calon_dpr_card
                calon_dpr_card.append({"Nama Calon": nama_calon, "Dapil": dapil, "Jenis Kelamin": jk, "Partai": partai,'No Urut':no_urut})

                all_data['Nama Lengkap'].append(calon_dpr_card[i]["Nama Calon"])
                all_data['Jenis Kelamin'].append(calon_dpr_card[i]["Jenis Kelamin"])
                all_data['Partai'].append(calon_dpr_card[i]["Partai"])
                all_data['No Urut'].append(calon_dpr_card[i]["No Urut"])
                all_data['Dapil'].append(calon_dpr_card[i]["Dapil"])

        all_data_list.extend(all_data.values())  


        df = pd.concat([pd.Series(v, name=k) for k, v in all_data.items()], axis=1)
        excel_file = f'excel/no_urut/output{option_index}_data_{calon_dpr_card[i]["Dapil"]}.xlsx'

        with pd.ExcelWriter(excel_file) as writer:
            df.to_excel(writer, sheet_name='profil', index=False, header=True)

        print(f"Semua data telah dikumpulkan dan disimpan ke dalam file Excel: {excel_file}\n \n")
        time.sleep(5)

                                 

def save_to_excel(data_list, excel_file):
    df = pd.DataFrame({'Data': data_list})
    df.to_excel(excel_file, index=False)

if __name__ == "__main__":
    main()


# Menutup WebDriver
# driver.quit()

