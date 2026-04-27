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
        
        total_dpr_element = Select(driver.find_element_by_name("tbl_ms_nasional_length"))
        total_dpr_element.select_by_value('200')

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
            'Tempat Lahir': [],
            'Tanggal Lahir': [],
            'Usia': [],
            'Jenis Kelamin': [],
            'Agama': [],
            'Status Perkawinan': [],
            'Status Disabilitas': [],
            'Pekerjaan':[],
            'Status Hukum':[],
            'Program Usulan':[],
            'Motivasi':[],
            'Program Usulan':[],
            'Status Hukum':[],
            'Partai':[],
            'No Urut':[]

        }
        all_alamat = {

            'Alamat Lengkap':[],
            'RT':[],    
            'RW' :[],   
            'Provinsi' :[],  
            'Kabupaten/Kota':[], 
            'Kecamatan' :[], 
            'Kelurahan'   :[],
            
     
        }

        all_pekerjaan ={
            'Nama Perusahaan': [],
            'Jabatan': [],
            'Tahun Masuk': [],
            'Tahun Keluar': []
        }

        all_pendidikan = {
            'Jenjang': [],
            'Institusi': [],
            'Masuk': [],
            'Keluar': []
        }

        all_kursus = {
            'Kursus': [],
            'Lembaga': [],
            'Nomor Sertifikat': [],
            'Masuk': [],
            'Keluar': []
        }

        all_organisasi = {
            'Nama Organisasi': [],
            'Jabatan': [],
            'Tahun Masuk': [],
            'Tahun Keluar': []
        }

        all_penghargaan = {
            'Nama Penghargaan': [],
            'Lembaga': [],
            'Tahun': []
        }

        all_pasangan = {
            'Nama Pasangan': [],
            'Status Pasangan': [],
            'Jumlah Anak': []
        }


        


        # Tunggu hingga semua elemen profil_form tersedia
        all_data_list = []
        all_alamat_list = []

        # Inisialisasi list calon_dpr_card
        calon_dpr_card = []
        profil_forms = []


        profil_form = WebDriverWait(driver, 100).until(
            EC.presence_of_all_elements_located((By.XPATH, '//form[@action="Dct_dpr/profile" and @method="post" and @enctype="multipart/form-data"]'))
        )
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
                # Tunggu hingga profil_button pada profil_form[i] tersedia
                profil_button = WebDriverWait(profil_forms[i], 1).until(
                    EC.presence_of_element_located((By.XPATH, './/input[@type="submit" and @value="PROFIL"]'))
                )


                # Dapatkan elemen-elemen terkait
                nama_calon_element = profil_forms[i].find_element(By.XPATH, './td[5]')
                dapil_element = profil_forms[i].find_element(By.XPATH, './td[2]')
                no_urut_element = profil_forms[i].find_element(By.XPATH, './td[3]')
                jk_element = profil_forms[i].find_element(By.XPATH, './td[6]')
                partai_element = profil_forms[i].find_element(By.XPATH, './td[1]')

                # Ambil nilai dari elemen-elemen tersebut
                nama_calon = nama_calon_element.text.strip().replace('Nama Calon: ', '')
                dapil = dapil_element.text.strip().replace('Dapil: ', '').replace('\n', '')
                jk = jk_element.text.strip().replace('Jenis Kelamin: ', '')
                no_urut = no_urut_element.text.strip().replace('nomor urut', '')
                partai = partai_element.text.strip().replace('Nama Partai: ', '')


                # Tambahkan data ke dalam calon_dpr_card
                calon_dpr_card.append({"Nama Calon": nama_calon, "Dapil": dapil, "Jenis Kelamin": jk, "Partai": partai, "No Urut":no_urut})
                

                # Periksa apakah tombol PROFIL dapat diklik
                if profil_button.is_enabled():
                    try:
                        current_handle = driver.current_window_handle    
                        # Buka tautan di tab atau jendela baru
                        profil_button.send_keys(Keys.CONTROL + Keys.RETURN)
                        # Tunggu hingga ada tab atau jendela baru terbuka
                        WebDriverWait(driver, 10).until(lambda driver: len(driver.window_handles) > 1)

                        # Dapatkan semua handle tab atau jendela yang sedang terbuka
                        all_handles = driver.window_handles

                        # Pindah ke tab atau jendela baru
                        driver.switch_to.window(all_handles[-1])
                        
                        profil_not_found = 0
                        profil(driver, all_data, calon_dpr_card, i)

                        alamat(driver, all_alamat, calon_dpr_card, i)
                        r_pekerjaan(driver, all_pekerjaan, calon_dpr_card,i)
                        r_pendidikan(driver, all_pendidikan, calon_dpr_card, i)
                        r_kursus_diklat(driver, all_kursus, calon_dpr_card, i)
                        r_organisasi(driver, all_organisasi, calon_dpr_card, i)
                        r_penghargaan(driver, all_penghargaan, calon_dpr_card, i)
                        r_pasangan(driver, all_pasangan, calon_dpr_card, i)
                        # =========================================MOTIVASI=============================================
                        try:
                            motivasi_elements = WebDriverWait(driver, 0).until(
                                EC.presence_of_all_elements_located((By.XPATH, '//div[@class="container"]/h3[contains(@class, "mt-3") and text()="MOTIVASI CALON"]/following-sibling::li[@class="list-group-item"]'))
                            )

                            # Loop untuk mengambil teks dari setiap elemen 'li' dan menggabungkannya dalam satu baris yang dipisahkan oleh strip
                            motivasi_data = '-'.join([element.text.strip() for element in motivasi_elements])

                            # Memasukkan data motivasi ke dalam dictionary 'all_data'
                            all_data.setdefault('Motivasi', []).append(motivasi_data)
                        except TimeoutException as e:
                            print(f"waktu abis, motivasi tidak ditemukan!  \n ================================================{i}")    
                            all_data['Motivasi'].append('-')
                        except NoSuchElementException:
                            all_data['Motivasi'].append('-')
                        # =========================================END MOTIVASI=============================================
                            

                        # =========================================PEKERJAAN=============================================
                        try:
                            pekerjaan_elements = WebDriverWait(driver, 0).until(
                                EC.presence_of_all_elements_located((By.XPATH, '//div[@class="container table-responsive"]/h3[contains(@class, "mt-3") and text()="PEKERJAAN"]/following-sibling::p'))
                            )

                            # Loop untuk mengambil teks dari setiap elemen 'p' dan menggabungkannya dalam satu baris yang dipisahkan oleh strip
                            pekerjaan_data = '-'.join([element.text.strip().replace('\x02', '') for element in pekerjaan_elements])

                            # Memasukkan data pekerjaan ke dalam dictionary 'all_data'
                            all_data.setdefault('Pekerjaan', []).append(pekerjaan_data)
                        except TimeoutException as e:
                            print(f"waktu abis, pekerjaan tidak ditemukan! \n ================================================{i}")    
                            all_data['Pekerjaan'].append('-')
                        except NoSuchElementException:
                            all_data['Pekerjaan'].append('-')    
                        # ========================================= END PEKERJAAN=============================================
                            

                            
                        # =========================================STATUS HUKUM=============================================
                        try:
                            sh_elements = WebDriverWait(driver, 0).until(
                                EC.presence_of_all_elements_located((By.XPATH, '//div[@class="container"]/h3[contains(@class, "mt-3") and text()="STATUS HUKUM"]/following-sibling::p'))
                            )

                            # Loop untuk mengambil teks dari setiap elemen 'p' dan menggabungkannya dalam satu baris yang dipisahkan oleh strip
                            sh_data = '-'.join([element.text.strip().replace('\x02', '') for element in sh_elements])

                            # Memasukkan data Status Hukum ke dalam dictionary 'all_data'
                            all_data.setdefault('Status Hukum', []).append(sh_data)
                        except TimeoutException as e:
                            print(f"waktu abis, status hukum tidak ditemukan! \n ================================================{i}")    
                            all_data['Status Hukum'].append('-')
                        except NoSuchElementException:
                            all_data['Status Hukum'].append('-')        
                        # =========================================END STATUS HUKUM============================================= 
                            

                        # =========================================PROGRAM USULAN=============================================
                        try:
                            p_usulan_elements = WebDriverWait(driver, 0).until(
                                EC.presence_of_all_elements_located((By.XPATH, '//div[@class="container"]/h3[contains(@class, "mt-3") and text()="PROGRAM USULAN"]/following-sibling::li[@class="list-group-item"]'))
                            )

                            # Loop untuk mengambil teks dari setiap elemen 'li' dan menggabungkannya dalam satu baris yang dipisahkan oleh strip
                            p_usulan_data = '-'.join([element.text.strip().replace('\x02', '') for element in p_usulan_elements])

                            # Memasukkan data Program Usulan ke dalam dictionary 'all_data'
                            all_data.setdefault('Program Usulan', []).append(p_usulan_data)
                            
                        except TimeoutException as e:
                            print(f"waktu abis, program usulan tidak ditemukan! \n ================================================{i}")    
                            all_data['Program Usulan'].append('-')
                        except NoSuchElementException:
                            all_data['Program Usulan'].append('-')        
                        # =========================================END PROGRAM USULAN=============================================                     
                        driver.close()    
                        driver.switch_to.window(current_handle)
                        

                    except TimeoutException:
                        print("Timeout! Tabel tidak dapat ditemukan.")
                        driver.close()    
                        driver.switch_to.window(current_handle)

            # Tangani jika elemen 'profil_button' tidak ditemukan
            except Exception as e:
                print(f"Elemen 'profil_button' tidak ditemukan di card {i}. Lanjutkan ke card berikutnya.{e}")
                profil_button = WebDriverWait(profil_forms[i], 1).until(
                    EC.presence_of_element_located((By.XPATH, './/a[@class="btn btn-danger" and text()="PROFIL"]'))
                )
                # Dapatkan elemen-elemen terkait
                nama_calon_element = profil_forms[i].find_element(By.XPATH, './td[5]')
                no_urut_element = profil_forms[i].find_element(By.XPATH, './td[3]')
                dapil_element = profil_forms[i].find_element(By.XPATH, './td[2]')
                jk_element = profil_forms[i].find_element(By.XPATH, './td[6]')
                partai_element = profil_forms[i].find_element(By.XPATH, './td[1]')

                # Ambil nilai dari elemen-elemen tersebut
                nama_calon = nama_calon_element.text.strip().replace('Nama Calon: ', '')
                dapil = dapil_element.text.strip().replace('Dapil: ', '').replace('\n', '')
                jk = jk_element.text.strip().replace('Jenis Kelamin: ', '')
                partai = partai_element.text.strip().replace('Nama Partai: ', '')
                no_urut = no_urut_element.text.strip().replace('nomor urut', '')

                # Tambahkan data dengan nilai default ke dalam calon_dpr_card
                calon_dpr_card.append({"Nama Calon": nama_calon, "Dapil": dapil, "Jenis Kelamin": jk, "Partai": partai,"No Urut":no_urut})

                all_data['Nama Lengkap'].append(calon_dpr_card[i]["Nama Calon"])
                all_data['Tempat Lahir'].append('-')
                all_data['Tanggal Lahir'].append('-')
                all_data['Usia'].append('-')
                all_data['Jenis Kelamin'].append(calon_dpr_card[i]["Jenis Kelamin"])
                all_data['Agama'].append('-')
                all_data['Status Perkawinan'].append('-')
                all_data['Status Disabilitas'].append('-')     
                all_data['Motivasi'].append('-')
                all_data['Pekerjaan'].append('-')
                all_data['Program Usulan'].append('-')  
                all_data['Status Hukum'].append('-') 
                all_data['Partai'].append(calon_dpr_card[i]["Partai"])
                all_data['No Urut'].append(calon_dpr_card[i]["No Urut"])

                
                all_alamat.setdefault('Alamat Lengkap', []).append('-')
                all_alamat.setdefault('RT', []).append('-')
                all_alamat.setdefault('RW', []).append('-')
                all_alamat.setdefault('Provinsi', []).append('-')
                all_alamat.setdefault('Kabupaten/Kota', []).append('-')
                all_alamat.setdefault('Kecamatan', []).append('-')
                all_alamat.setdefault('Kelurahan', []).append('-')
                all_alamat.setdefault('Data Milik', []).append(calon_dpr_card[i]["Nama Calon"])
                all_alamat.setdefault('Dapil', []).append(calon_dpr_card[i]["Dapil"])

                all_pekerjaan.setdefault('Nama Perusahaan', []).append('-')
                all_pekerjaan.setdefault('Jabatan', []).append('-')
                all_pekerjaan.setdefault('Tahun Masuk', []).append('-')
                all_pekerjaan.setdefault('Tahun Keluar', []).append('-')
                all_pekerjaan.setdefault('Data Milik', []).append(calon_dpr_card[i]["Nama Calon"])
                all_pekerjaan.setdefault('Dapil', []).append(calon_dpr_card[i]["Dapil"])

                all_pendidikan.setdefault('Jenjang', []).append('-')
                all_pendidikan.setdefault('Institusi', []).append('-')
                all_pendidikan.setdefault('Masuk', []).append('-')
                all_pendidikan.setdefault('Keluar', []).append('-')
                all_pendidikan.setdefault('Data Milik', []).append(calon_dpr_card[i]["Nama Calon"])
                all_pendidikan.setdefault('Dapil', []).append(calon_dpr_card[i]["Dapil"]) 

                all_kursus.setdefault('Kursus', []).append('-')
                all_kursus.setdefault('Lembaga', []).append('-')
                all_kursus.setdefault('Nomor Sertifikat', []).append('-')
                all_kursus.setdefault('Masuk', []).append('-')
                all_kursus.setdefault('Keluar', []).append('-')
                all_kursus.setdefault('Data Milik', []).append(calon_dpr_card[i]["Nama Calon"])
                all_kursus.setdefault('Dapil', []).append(calon_dpr_card[i]["Dapil"])

                all_organisasi.setdefault('Nama Organisasi', []).append('-')
                all_organisasi.setdefault('Jabatan', []).append('-')
                all_organisasi.setdefault('Tahun Masuk', []).append('-')
                all_organisasi.setdefault('Tahun Keluar', []).append('-')
                all_organisasi.setdefault('Data Milik', []).append(calon_dpr_card[i]["Nama Calon"])
                all_organisasi.setdefault('Dapil', []).append(calon_dpr_card[i]["Dapil"])

                all_penghargaan.setdefault('Nama Penghargaan', []).append('-')
                all_penghargaan.setdefault('Lembaga', []).append('-')
                all_penghargaan.setdefault('Tahun', []).append('-')     
                all_penghargaan.setdefault('Data Milik', []).append(calon_dpr_card[i]["Nama Calon"])
                all_penghargaan.setdefault('Dapil', []).append(calon_dpr_card[i]["Dapil"])   

                all_pasangan.setdefault('Nama Pasangan', []).append('-')
                all_pasangan.setdefault('Status Pasangan', []).append('-')
                all_pasangan.setdefault('Jumlah Anak', []).append('-')     
                all_pasangan.setdefault('Data Milik', []).append(calon_dpr_card[i]["Nama Calon"])
                all_pasangan.setdefault('Dapil', []).append(calon_dpr_card[i]["Dapil"])  
                continue


        all_data_list.extend(all_data.values())  

        all_alamat_list.extend(all_alamat.values()) 
        # Membuat DataFrame dari all_data_list

        df = pd.concat([pd.Series(v, name=k) for k, v in all_data.items()], axis=1)
        df.columns = df.columns.str.replace(':', '')


        da = pd.concat([pd.Series(v, name=k) for k, v in all_alamat.items()], axis=1)
        db = pd.concat([pd.Series(v, name=k) for k, v in all_pekerjaan.items()], axis=1)
        dc = pd.concat([pd.Series(v, name=k) for k, v in all_pendidikan.items()], axis=1)
        dd = pd.concat([pd.Series(v, name=k) for k, v in all_kursus.items()], axis=1)
        de = pd.concat([pd.Series(v, name=k) for k, v in all_organisasi.items()], axis=1)
        dg = pd.concat([pd.Series(v, name=k) for k, v in all_penghargaan.items()], axis=1)
        dh = pd.concat([pd.Series(v, name=k) for k, v in all_pasangan.items()], axis=1)
        # Menyimpan DataFrame ke dalam file Excel dengan worksheet bernama "profil"
        excel_file = f'excel/profil_output/output{option_index}_data_{calon_dpr_card[i]["Dapil"]}.xlsx'

        with pd.ExcelWriter(excel_file) as writer:
            df.to_excel(writer, sheet_name='profil', index=False, header=True)
            da.to_excel(writer, sheet_name='alamat', index=False, header=True)
            db.to_excel(writer, sheet_name='pekerjaan', index=False, header=True)
            dc.to_excel(writer, sheet_name='pendidikan', index=False, header=True)
            dd.to_excel(writer, sheet_name='kursus', index=False, header=True)
            de.to_excel(writer, sheet_name='organisasi', index=False, header=True)
            dg.to_excel(writer, sheet_name='penghargaan', index=False, header=True)
            dh.to_excel(writer, sheet_name='pasangan', index=False, header=True)

        print(f"Semua data telah dikumpulkan dan disimpan ke dalam file Excel: {excel_file}\n \n")
        time.sleep(5)

                                 

def save_to_excel(data_list, excel_file):
    df = pd.DataFrame({'Data': data_list})
    df.to_excel(excel_file, index=False)

# Fungsi untuk profil
def profil(driver, all_data, calon_dpr_card, i):
    # Tunggu hingga elemen tabel muncul (sesuaikan dengan kebutuhan Anda)
    wait = WebDriverWait(driver, 2)
    # Tunggu hingga elemen tabel muncul
    
    
    # Mengekstrak informasi dari tabel
    try:
        table = wait.until(EC.presence_of_element_located((By.CLASS_NAME, 'table-striped')))
        rows = table.find_elements(By.TAG_NAME, 'tr')
        # for row in rows:
        #     cells = row.find_elements(By.TAG_NAME, 'td')
            
        #     # Pastikan panjang cells mencukupi sebelum mengakses elemennya
        if len(rows) >= 8:
            all_data['Nama Lengkap'].append(rows[0].find_elements(By.TAG_NAME, 'td')[1].text.strip())
            all_data['Tempat Lahir'].append(rows[1].find_elements(By.TAG_NAME, 'td')[1].text.strip())
            all_data['Tanggal Lahir'].append(rows[2].find_elements(By.TAG_NAME, 'td')[1].text.strip())
            all_data['Usia'].append(rows[3].find_elements(By.TAG_NAME, 'td')[1].text.strip())
            all_data['Jenis Kelamin'].append(rows[4].find_elements(By.TAG_NAME, 'td')[1].text.strip())
            all_data['Agama'].append(rows[5].find_elements(By.TAG_NAME, 'td')[1].text.strip())
            all_data['Status Perkawinan'].append(rows[6].find_elements(By.TAG_NAME, 'td')[1].text.strip())
            all_data['Status Disabilitas'].append(rows[7].find_elements(By.TAG_NAME, 'td')[1].text.strip())
            all_data['Partai'].append(calon_dpr_card[i]["Partai"])
            
        else:
            # Jika elemen tabel tidak memiliki panjang yang cukup, lakukan tindakan alternatif
            print("Elemen tabel tidak memiliki panjang yang cukup.")
            all_data['Nama Lengkap'].append(calon_dpr_card[i]["Nama Calon"])
            all_data['Tempat Lahir'].append('-')
            all_data['Tanggal Lahir'].append('-')
            all_data['Usia'].append('-')
            all_data['Jenis Kelamin'].append(calon_dpr_card[i]["Jenis Kelamin"])
            all_data['Agama'].append('-')
            all_data['Status Perkawinan'].append('-')
            all_data['Status Disabilitas'].append('-')
            all_data['Partai'].append(calon_dpr_card[i]["Partai"])


    except NoSuchElementException:        
            all_data['Nama Lengkap'].append(calon_dpr_card[i]["Nama Calon"])
            all_data['Tempat Lahir'].append('-')
            all_data['Tanggal Lahir'].append('-')
            all_data['Usia'].append('-')
            all_data['Jenis Kelamin'].append(calon_dpr_card[i]["Jenis Kelamin"])
            all_data['Agama'].append('-')
            all_data['Status Perkawinan'].append('-')
            all_data['Status Disabilitas'].append('-')
            all_data['Partai'].append(calon_dpr_card[i]["Partai"])

    except IndexError:        
            all_data['Nama Lengkap'].append(calon_dpr_card[i]["Nama Calon"])
            all_data['Tempat Lahir'].append('-')
            all_data['Tanggal Lahir'].append('-')
            all_data['Usia'].append('-')
            all_data['Jenis Kelamin'].append(calon_dpr_card[i]["Jenis Kelamin"])
            all_data['Agama'].append('-')
            all_data['Status Perkawinan'].append('-')
            all_data['Status Disabilitas'].append('-') 
            all_data['Partai'].append(calon_dpr_card[i]["Partai"])

    except TimeoutException:
        # Menangani ketika waktu tunggu telah tercapai tanpa menemukan elemen
        print("Waktu tunggu telah tercapai tanpa menemukan elemen tabel.")
        with open('sus_output_person.txt', 'a') as notepad_file:
            notepad_file.write(f"output ke {i} dapil : {calon_dpr_card[i]['Dapil']}\n    ")


        all_data['Nama Lengkap'].append(calon_dpr_card[i]["Nama Calon"])
        all_data['Tempat Lahir'].append('-')
        all_data['Tanggal Lahir'].append('-')
        all_data['Usia'].append('-')
        all_data['Jenis Kelamin'].append(calon_dpr_card[i]["Jenis Kelamin"])
        all_data['Agama'].append('-')
        all_data['Status Perkawinan'].append('-')
        all_data['Status Disabilitas'].append('-')   
        all_data['Partai'].append(calon_dpr_card[i]["Partai"])                
        
def alamat(driver, all_alamat, calon_dpr_card, i):
    alamat_elements = driver.find_elements(By.XPATH, '//div[@class="container"]/h3[contains(@class, "mt-3") and text()="ALAMAT"]/following-sibling::li[contains(@class, "list-group-item")]')
    # Pastikan panjang alamat_value_combined mencukupi sebelum mengakses indeks
    if len(alamat_elements) >= 7:
        try:
            all_alamat.setdefault('Alamat Lengkap', []).append(alamat_elements[0].text.split(': ')[1])
        except IndexError:
            all_alamat.setdefault('Alamat Lengkap', []).append('-')

        try:
            all_alamat.setdefault('RT', []).append(alamat_elements[1].text.split(': ')[1])
        except IndexError:
            all_alamat.setdefault('RT', []).append('-')

        try:
            all_alamat.setdefault('RW', []).append(alamat_elements[2].text.split(': ')[1])
        except IndexError:
            all_alamat.setdefault('RW', []).append('-')

        try:
            all_alamat.setdefault('Provinsi', []).append(alamat_elements[3].text.split(': ')[1])
        except IndexError:
            all_alamat.setdefault('Provinsi', []).append('-')

        try:
            all_alamat.setdefault('Kabupaten/Kota', []).append(alamat_elements[4].text.split(': ')[1])
        except IndexError:
            all_alamat.setdefault('Kabupaten/Kota', []).append('-')

        try:
            all_alamat.setdefault('Kecamatan', []).append(alamat_elements[5].text.split(': ')[1])
        except IndexError:
            all_alamat.setdefault('Kecamatan', []).append('-')

        try:
            all_alamat.setdefault('Kelurahan', []).append(alamat_elements[6].text.split(': ')[1])
        except IndexError:
            all_alamat.setdefault('Kelurahan', []).append('-')
            
        all_alamat.setdefault('Data Milik', []).append(calon_dpr_card[i]["Nama Calon"])
        all_alamat.setdefault('Dapil', []).append(calon_dpr_card[i]["Dapil"])   
    else:
        print(f"Alamat Tidak Ditemukan!")
        all_alamat.setdefault('Alamat Lengkap', []).append('-')
        all_alamat.setdefault('RT', []).append('-')
        all_alamat.setdefault('RW', []).append('-')
        all_alamat.setdefault('Provinsi', []).append('-')
        all_alamat.setdefault('Kabupaten/Kota', []).append('-')
        all_alamat.setdefault('Kecamatan', []).append('-')
        all_alamat.setdefault('Kelurahan', []).append('-')
        all_alamat.setdefault('Data Milik', []).append(calon_dpr_card[i]["Nama Calon"])
        all_alamat.setdefault('Dapil', []).append(calon_dpr_card[i]["Dapil"])


def r_pekerjaan(driver, all_pekerjaan, calon_dpr_card, i):
    try:
        riwayat_kerja = driver.find_element(By.XPATH, '//div[@class="container table-responsive"]/h3[contains(@class, "mt-3") and text()="RIWAYAT PEKERJAAN"]').find_element(By.XPATH, './following-sibling::table[@class="table table-bordered"]').find_elements(By.TAG_NAME, 'tr')
    
        for rk_element in riwayat_kerja:
            # Temukan semua kolom <td> di dalam baris
            cells = rk_element.find_elements(By.TAG_NAME, 'td')

            # Pastikan kita memiliki cukup kolom untuk diekstrak
            if len(cells) == 4:
                # Ekstrak teks dari setiap sel
                try:
                    all_pekerjaan.setdefault('Nama Perusahaan', []).append(cells[0].text)
                except IndexError:
                    all_pekerjaan.setdefault('Nama Perusahaan', []).append('-')

                try:
                    all_pekerjaan.setdefault('Jabatan', []).append(cells[1].text)
                except IndexError:
                    all_pekerjaan.setdefault('Jabatan', []).append('-')

                try:
                    all_pekerjaan.setdefault('Tahun Masuk', []).append(cells[2].text)
                except IndexError:
                    all_pekerjaan.setdefault('Tahun Masuk', []).append('-')

                try:
                    all_pekerjaan.setdefault('Tahun Keluar', []).append(cells[3].text)
                except IndexError:
                    all_pekerjaan.setdefault('Tahun Keluar', []).append('-')

                all_pekerjaan.setdefault('Data Milik', []).append(calon_dpr_card[i]["Nama Calon"])
                all_pekerjaan.setdefault('Dapil', []).append(calon_dpr_card[i]["Dapil"])

    except NoSuchElementException:

        print(f"riwayat pekerjaan tidak ditemukan")
        all_pekerjaan.setdefault('Nama Perusahaan', []).append('-')
        all_pekerjaan.setdefault('Jabatan', []).append('-')
        all_pekerjaan.setdefault('Tahun Masuk', []).append('-')
        all_pekerjaan.setdefault('Tahun Keluar', []).append('-')
        all_pekerjaan.setdefault('Data Milik', []).append(calon_dpr_card[i]["Nama Calon"])
        all_pekerjaan.setdefault('Dapil', []).append(calon_dpr_card[i]["Dapil"])

def r_pendidikan(driver, all_pendidikan, calon_dpr_card, i):
    try:
        riwayat_pendidikan = driver.find_element(By.XPATH, '//div[@class="container table-responsive"]/h3[contains(@class, "mt-3") and text()="RIWAYAT PENDIDIKAN"]').find_element(By.XPATH, './following-sibling::table[@class="table table-bordered"]').find_elements(By.TAG_NAME, 'tr')
    
        for rp_element in riwayat_pendidikan:
            # Temukan semua kolom <td> di dalam baris
            cells = rp_element.find_elements(By.TAG_NAME, 'td')

            # Pastikan kita memiliki cukup kolom untuk diekstrak
            if len(cells) == 4:
                # Ekstrak teks dari setiap sel
                try:
                    all_pendidikan.setdefault('Jenjang', []).append(cells[0].text)
                except IndexError:
                    all_pendidikan.setdefault('Jenjang', []).append('-')

                try:
                    all_pendidikan.setdefault('Institusi', []).append(cells[1].text)
                except IndexError:
                    all_pendidikan.setdefault('Institusi', []).append('-')

                try:
                    all_pendidikan.setdefault('Masuk', []).append(cells[2].text)
                except IndexError:
                    all_pendidikan.setdefault('Masuk', []).append('-')

                try:
                    all_pendidikan.setdefault('Keluar', []).append(cells[3].text)
                except IndexError:
                    all_pendidikan.setdefault('Keluar', []).append('-')

                all_pendidikan.setdefault('Data Milik', []).append(calon_dpr_card[i]["Nama Calon"])
                all_pendidikan.setdefault('Dapil', []).append(calon_dpr_card[i]["Dapil"]) 

    except NoSuchElementException:
        print(f"riwayat pendidikan tidak ditemukan")
        all_pendidikan.setdefault('Jenjang', []).append('-')
        all_pendidikan.setdefault('Institusi', []).append('-')
        all_pendidikan.setdefault('Masuk', []).append('-')
        all_pendidikan.setdefault('Keluar', []).append('-')
        all_pendidikan.setdefault('Data Milik', []).append(calon_dpr_card[i]["Nama Calon"])
        all_pendidikan.setdefault('Dapil', []).append(calon_dpr_card[i]["Dapil"]) 
        

def r_kursus_diklat(driver, all_kursus, calon_dpr_card, i):
    try:
        riwayat_kursus_diklat = driver.find_element(By.XPATH, '//div[@class="container table-responsive"]/h3[contains(@class, "mt-3") and text()="RIWAYAT KURSUS DAN DIKLAT"]').find_element(By.XPATH, './following-sibling::table[@class="table table-bordered"]').find_elements(By.TAG_NAME, 'tr')

        for rkd_element in riwayat_kursus_diklat:
            # Temukan semua kolom <td> di dalam baris
            cells = rkd_element.find_elements(By.TAG_NAME, 'td')

            # Pastikan kita memiliki cukup kolom untuk diekstrak
            if len(cells) == 5:
                # Ekstrak teks dari setiap sel
                try:
                    all_kursus.setdefault('Kursus', []).append(cells[0].text)
                except IndexError:
                    all_kursus.setdefault('Kursus', []).append('-')

                try:
                    all_kursus.setdefault('Lembaga', []).append(cells[1].text)
                except IndexError:
                    all_kursus.setdefault('Lembaga', []).append('-')

                try:
                    all_kursus.setdefault('Nomor Sertifikat', []).append(cells[2].text)
                except IndexError:
                    all_kursus.setdefault('Nomor Sertifikat', []).append('-')

                try:
                    all_kursus.setdefault('Masuk', []).append(cells[3].text)
                except IndexError:
                    all_kursus.setdefault('Masuk', []).append('-')   

                try:
                    all_kursus.setdefault('Keluar', []).append(cells[4].text)
                except IndexError:
                    all_kursus.setdefault('Keluar', []).append('-')

                all_kursus.setdefault('Data Milik', []).append(calon_dpr_card[i]["Nama Calon"])
                all_kursus.setdefault('Dapil', []).append(calon_dpr_card[i]["Dapil"])

    except NoSuchElementException:
        print(f"riwayat kursus tidak ditemukan")
        all_kursus.setdefault('Kursus', []).append('-')
        all_kursus.setdefault('Lembaga', []).append('-')
        all_kursus.setdefault('Nomor Sertifikat', []).append('-')
        all_kursus.setdefault('Masuk', []).append('-')
        all_kursus.setdefault('Keluar', []).append('-')
        all_kursus.setdefault('Data Milik', []).append(calon_dpr_card[i]["Nama Calon"])
        all_kursus.setdefault('Dapil', []).append(calon_dpr_card[i]["Dapil"])

def r_organisasi(driver, all_organisasi , calon_dpr_card, i):
    try:
        riwayat_organisasi = driver.find_element(By.XPATH, '//div[@class="container table-responsive"]/h3[contains(@class, "mt-3") and text()="RIWAYAT ORGANISASI"]').find_element(By.XPATH, './following-sibling::table[@class="table table-bordered"]').find_elements(By.TAG_NAME, 'tr')
    
        for ro_element in riwayat_organisasi:
            # Temukan semua kolom <td> di dalam baris
            cells = ro_element.find_elements(By.TAG_NAME, 'td')
            
            # Pastikan kita memiliki cukup kolom untuk diekstrak
            if len(cells) == 4:
                # Ekstrak teks dari setiap sel
                try:
                    all_organisasi.setdefault('Nama Organisasi', []).append(cells[0].text)
                except IndexError:
                    all_organisasi.setdefault('Nama Organisasi', []).append('-')

                try:
                    all_organisasi.setdefault('Jabatan', []).append(cells[1].text)
                except IndexError:
                    all_organisasi.setdefault('Jabatan', []).append('-')

                try:
                    all_organisasi.setdefault('Tahun Masuk', []).append(cells[2].text)
                except IndexError:
                    all_organisasi.setdefault('Tahun Masuk', []).append('-')

                try:
                    all_organisasi.setdefault('Tahun Keluar', []).append(cells[3].text)
                except IndexError:
                    all_organisasi.setdefault('Tahun Keluar', []).append('-')

                all_organisasi.setdefault('Data Milik', []).append(calon_dpr_card[i]["Nama Calon"])
                all_organisasi.setdefault('Dapil', []).append(calon_dpr_card[i]["Dapil"])

    except NoSuchElementException:
        print(f"riwayat organisasi tidak ditemukan")
        all_organisasi.setdefault('Nama Organisasi', []).append('-')
        all_organisasi.setdefault('Jabatan', []).append('-')
        all_organisasi.setdefault('Tahun Masuk', []).append('-')
        all_organisasi.setdefault('Tahun Keluar', []).append('-')
        all_organisasi.setdefault('Data Milik', []).append(calon_dpr_card[i]["Nama Calon"])
        all_organisasi.setdefault('Dapil', []).append(calon_dpr_card[i]["Dapil"])

   

def r_penghargaan(driver, all_penghargaan, calon_dpr_card, i):
    try:
        riwayat_penghargaan = driver.find_element(By.XPATH, '//div[@class="container table-responsive"]/h3[contains(@class, "mt-3") and text()="RIWAYAT PENGHARGAAN"]').find_element(By.XPATH, './following-sibling::table[@class="table table-bordered"]').find_elements(By.TAG_NAME, 'tr')

        for rpe_element in riwayat_penghargaan:
            # Temukan semua kolom <td> di dalam baris
            cells = rpe_element.find_elements(By.TAG_NAME, 'td')

            # Pastikan kita memiliki cukup kolom untuk diekstrak
            if len(cells) == 3:
                # Ekstrak teks dari setiap sel
                try:
                    all_penghargaan.setdefault('Nama Penghargaan', []).append(cells[0].text)
                except IndexError:
                    all_penghargaan.setdefault('Nama Penghargaan', []).append('-')

                try:
                    all_penghargaan.setdefault('Lembaga', []).append(cells[1].text)
                except IndexError:
                    all_penghargaan.setdefault('Lembaga', []).append('-')

                try:
                    all_penghargaan.setdefault('Tahun', []).append(cells[2].text)
                except IndexError:
                    all_penghargaan.setdefault('Tahun', []).append('-')
                all_penghargaan.setdefault('Data Milik', []).append(calon_dpr_card[i]["Nama Calon"])
                all_penghargaan.setdefault('Dapil', []).append(calon_dpr_card[i]["Dapil"])
    except NoSuchElementException:
        print(f"riwayat penghargaan tidak ditemukan")
        all_penghargaan.setdefault('Nama Penghargaan', []).append('-')
        all_penghargaan.setdefault('Lembaga', []).append('-')
        all_penghargaan.setdefault('Tahun', []).append('-')     
        all_penghargaan.setdefault('Data Milik', []).append(calon_dpr_card[i]["Nama Calon"])
        all_penghargaan.setdefault('Dapil', []).append(calon_dpr_card[i]["Dapil"])       




def r_pasangan(driver, all_pasangan, calon_dpr_card, i):

    try:
        riwayat_pasangan = driver.find_element(By.XPATH, '//div[@class="container table-responsive"]/h3[contains(@class, "mt-3") and text()="RIWAYAT PASANGAN"]').find_element(By.XPATH, './following-sibling::table[@class="table table-bordered"]').find_elements(By.TAG_NAME, 'tr')

        for rpa_element in riwayat_pasangan:
            # Temukan semua kolom <td> di dalam baris
            cells = rpa_element.find_elements(By.TAG_NAME, 'td')

            # Pastikan kita memiliki cukup kolom untuk diekstrak
            if len(cells) == 3:
                # Ekstrak teks dari setiap sel
                try:
                    all_pasangan.setdefault('Nama Pasangan', []).append(cells[0].text)
                except IndexError:
                    all_pasangan.setdefault('Nama Pasangan', []).append('-')

                try:
                    all_pasangan.setdefault('Status Pasangan', []).append(cells[1].text)
                except IndexError:
                    all_pasangan.setdefault('Status Pasangan', []).append('-')

                try:
                    all_pasangan.setdefault('Jumlah Anak', []).append(cells[2].text)
                except IndexError:
                    all_pasangan.setdefault('Jumlah Anak', []).append('-')

                all_pasangan.setdefault('Data Milik', []).append(calon_dpr_card[i]["Nama Calon"])
                all_pasangan.setdefault('Dapil', []).append(calon_dpr_card[i]["Dapil"])


    except NoSuchElementException:
        print(f"riwayat pasangan tidak ditemukan")
        all_pasangan.setdefault('Nama Pasangan', []).append('-')
        all_pasangan.setdefault('Status Pasangan', []).append('-')
        all_pasangan.setdefault('Jumlah Anak', []).append('-')     
        all_pasangan.setdefault('Data Milik', []).append(calon_dpr_card[i]["Nama Calon"])
        all_pasangan.setdefault('Dapil', []).append(calon_dpr_card[i]["Dapil"])        

if __name__ == "__main__":
    main()


# Menutup WebDriver
# driver.quit()

