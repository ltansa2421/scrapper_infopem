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


# Path lengkap ke chromedriver.exe di komputer Anda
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



# Iterasi melalui semua opsi (mulai dari indeks 1) dan tambahkan teksnya ke dalam list
for option_index in range(1, len(all_options)):
    with open('data_tokoh.txt', 'a', encoding='utf-8') as file:
        # option = all_options[option_index]
        select.select_by_index(option_index)    
        # Simpan nilai opsi yang dipilih sebelum kembali
        select_element = WebDriverWait(driver, 100).until(EC.presence_of_element_located((By.ID, 'filterDapil')))
        select = Select(select_element)
        selected_option_before_back = select.first_selected_option.text

        
    
        # Dapatkan teks dari opsi
        # option_text = all_options[option_index].text.strip()
        option_text = selected_option_before_back
        

        print(f"======================= {option_text} ({option_index})======================================")
        file.write(f"======================= {option_text} ({option_index})======================================\n")

        

        # Menunggu hingga elemen table muncul setelah memilih opsi
        try:
            table = WebDriverWait(driver, 300).until(EC.presence_of_element_located((By.CLASS_NAME, 'table')))
        except TimeoutException:
            print(f"TimeoutException: Tidak dapat menemukan elemen table setelah memilih opsi {option_index}. Lanjutkan ke opsi berikutnya.")
            continue

        # Mendapatkan HTML halaman setelah semua data tokoh-tokoh dimuat
        html = driver.page_source

        # Menggunakan BeautifulSoup untuk mengekstrak data dari HTML
        soup = BeautifulSoup(html, 'html.parser')

        odd_elements = soup.find_all('tr', class_='odd')
        even_elements = soup.find_all('tr', class_='even')

        # Menampilkan jumlah tokoh

        skip_button_xpath = '//a[@href="#" and @class="btn btn-danger"]'

        # XPath untuk form dengan tombol PROFIL
        profil_form_xpath = '//form[@action="Dct_dpr/profile" and @method="post" and @enctype="multipart/form-data" and .//input[@type="submit" and @style="font-size:10px;" and contains(@class, "btn-secondary") and @value="PROFIL"]]'

        # Dapatkan semua form yang cocok dengan kriteria
        profil_forms = WebDriverWait(driver, 5).until(
            EC.presence_of_all_elements_located((By.XPATH, '//form[@action="Dct_dpr/profile" and @method="post" and @enctype="multipart/form-data"]'))
        )
        total_card=len(profil_forms)

        # Loop untuk setiap form
        for i in range(total_card):
            # Dapatkan nilai id_calon_dpr dari elemen input
            options_list.append(option_index)
            try:
                id_calon_dpr_inputs = WebDriverWait(driver, 5).until(
                    EC.presence_of_all_elements_located((By.XPATH, f'(.//form[@action="Dct_dpr/profile" and @method="post" and @enctype="multipart/form-data"])[{i + 1}]//input[@type="hidden" and @name="id_calon_dpr"]'))
                )
                # id_calon_dpr_inputs = profil_forms[i].find_elements(By.XPATH, './/input[@type="hidden" and @name="id_calon_dpr"]') 
            # Periksa apakah elemen ditemukan
            except IndexError:
                print(f"Elemen 'id_calon_dpr' tidak ditemukan di card {i+1}. Lanjutkan ke card berikutnya.")
                continue

            id_calon_dpr_value = id_calon_dpr_inputs[0].get_attribute('value')

            # Coba klik tombol PROFIL di dalam form

            profil_button = profil_forms[i].find_element(By.XPATH, './/input[@type="submit" and @value="PROFIL"]')

            # Periksa apakah tombol PROFIL dapat diklik
            if profil_button.is_enabled():
                try:
                    profil_button.click()

                    # Tunggu hingga elemen tabel muncul (sesuaikan dengan kebutuhan Anda)
                    wait = WebDriverWait(driver, 30)
                    
                    
                    table = WebDriverWait(driver, 30).until(EC.presence_of_element_located((By.CLASS_NAME, 'table-striped')))    
                    # Mengekstrak informasi dari tabel
                    rows = table.find_elements(By.TAG_NAME, 'tr')
                    if rows:
                        # Proses setiap baris tabel
                        for row in rows:
                            columns = row.find_elements(By.TAG_NAME, 'td')
                            if columns:
                                label = columns[0].text.strip()
                                value = columns[1].text.strip()
                                print(f"{label} {value}")

                                # Menulis data ke dalam file
                                file.write(f"{label} {value}\n")
                    else:
                    # Jika tombol PROFIL tidak dapat diklik, lakukan tindakan alternatif
                        print(f"Tombol PROFIL tidak dapat diklik di card {i + 1}. Melanjutkan ke card berikutnya.")
                        continue
                except TimeoutException:
                    print("Timeout! Tabel tidak dapat ditemukan.")
                    driver.back()

                    # Tunggu hingga elemen <select> muncul setelah kembali
                    select_element_after_back = WebDriverWait(driver, 300).until(
                        EC.presence_of_element_located((By.ID, 'filterDapil'))
                    )

                    # Ganti objek select dengan yang baru
                    select = Select(select_element_after_back)

                    # Tampilkan nilai opsi yang dipilih setelah kembali
                    current_selected_option_after_back = select.first_selected_option.text
                    print(f"Selected Option After Back: {current_selected_option_after_back}")

                    # Periksa apakah nilai opsi yang dipilih sesuai setelah kembali
                    if current_selected_option_after_back != selected_option_before_back:
                        print(f"Nilai opsi tidak sesuai setelah kembali. Menyesuaikan nilai opsi...")
                        select.select_by_visible_text(selected_option_before_back)
                    # Tambahkan tindakan alternatif jika tabel tidak ditemukan

                    profil_forms = WebDriverWait(driver, 300).until(
                    EC.presence_of_all_elements_located((By.XPATH, '//form[@action="Dct_dpr/profile" and @method="post" and @enctype="multipart/form-data"]'))
                    )

                    continue

                    

                # Tunggu hingga elemen MOTIVASI muncul
                try:
                    motivasi = driver.find_element(By.XPATH, '//div[@class="container"]/h3[contains(@class, "mt-3") and text()="MOTIVASI CALON"]/following-sibling::li[@class="list-group-item"]').text.strip()
                    print(f"motivasi: {motivasi}\n")
                    file.write(f"motivasi: {motivasi}\n")
                except TimeoutException as e:
                    print(f"TimeoutException: {e} \n ================================================")    
                except NoSuchElementException:
                    print(f"motivasi: -\n")
                    file.write(f"motivasi: -\n") 
                    
                try:
                    alamat_elements = driver.find_elements(By.XPATH, '//div[@class="container"]/h3[contains(@class, "mt-3") and text()="ALAMAT"]/following-sibling::li[contains(@class, "list-group-item")]')

                    # Loop untuk setiap elemen <h3> dan <li>
                    for alamat_element in alamat_elements:
                        # Ekstrak teks dari elemen <h3> atau <li>
                        text = alamat_element.text

                        # Pisahkan label dan nilai menggunakan ":" sebagai pemisah
                        label, value = text.split(':', 1)
                        alamat_label = label.strip()
                        alamat_value = value.strip()

                        # Print dan tulis data ke dalam file
                        print(f"{alamat_label} {alamat_value}")
                        file.write(f"{alamat_label} {alamat_value}\n")
                    file.write(f"\n")  
                except TimeoutException as e:
                    print(f"TimeoutException: {e} \n ================================================")
                except NoSuchElementException:

                    file.write(f"Alamat lengkap: -\n")
                    file.write(f"RT: -\n")
                    file.write(f"RW: -\n")
                    file.write(f"Provinsi: -\n")
                    file.write(f"Kabupaten/Kota: -\n")
                    file.write(f"Kecamatan: -\n")
                    file.write(f"Kelurahan: -\n")

                try:
                    pekerjaan = driver.find_element(By.XPATH, '//div[@class="container table-responsive"]/h3[contains(@class, "mt-3") and text()="PEKERJAAN"]/following-sibling::p').text.strip()

                    file.write(f"pekerjaan: {pekerjaan}\n")
                except TimeoutException as e:
                    print(f"TimeoutException: {e} \n ================================================")    
                except NoSuchElementException:

                    file.write(f"pekerjaan: -\n")

                try:    
                    riwayat_kerja = driver.find_element(By.XPATH, '//div[@class="container table-responsive"]/h3[contains(@class, "mt-3") and text()="RIWAYAT PEKERJAAN"]').find_element(By.XPATH, './following-sibling::table[@class="table table-bordered"]').find_elements(By.TAG_NAME, 'tr')

                    for rk_element in riwayat_kerja:
                        # Temukan semua kolom <td> di dalam baris
                        cells = rk_element.find_elements(By.TAG_NAME, 'td')

                        # Pastikan kita memiliki cukup kolom untuk diekstrak
                        if len(cells) == 4:
                            # Ekstrak teks dari setiap sel
                            nama_perusahaan = cells[0].text.strip()
                            jabatan = cells[1].text.strip()
                            tahun_masuk = cells[2].text.strip()
                            tahun_keluar = cells[3].text.strip()

                            file.write(f"Nama Perusahaan / Lembaga: {nama_perusahaan}\n")
                            file.write(f"Jabatan: {jabatan}\n")
                            file.write(f"Tahun Masuk: {tahun_masuk}\n")
                            file.write(f"Tahun Keluar: {tahun_keluar}\n")

                except NoSuchElementException:

                    file.write(f"Nama Perusahaan / Lembaga: -\n")
                    file.write(f"Jabatan: -\n")
                    file.write(f"Tahun Masuk: -\n")
                    file.write(f"Tahun Keluar: -\n\n")
                # Tambahkan baris kosong di antara setiap entri
                    file.write(f"\n")
                try:
                    status_hukum = driver.find_element(By.XPATH, '//div[@class="container"]/h3[contains(@class, "mt-3") and text()="STATUS HUKUM"]/following-sibling::p').text.strip()
                    file.write(f"Status Hukum: {status_hukum}\n")
                except TimeoutException as e:
                    print(f"TimeoutException: {e} \n ================================================")    
                except NoSuchElementException:

                    file.write(f"Status Hukum: -\n")

                try:
                    riwayat_pendidikan = driver.find_element(By.XPATH, '//div[@class="container table-responsive"]/h3[contains(@class, "mt-3") and text()="RIWAYAT PENDIDIKAN"]').find_element(By.XPATH, './following-sibling::table[@class="table table-bordered"]').find_elements(By.TAG_NAME, 'tr')

                    for rp_element in riwayat_pendidikan:
                        # Temukan semua kolom <td> di dalam baris
                        cells = rp_element.find_elements(By.TAG_NAME, 'td')

                        # Pastikan kita memiliki cukup kolom untuk diekstrak
                        if len(cells) == 4:
                            # Ekstrak teks dari setiap sel
                            jenjang = cells[0].text.strip()
                            institusi = cells[1].text.strip()
                            masuk = cells[2].text.strip()
                            keluar = cells[3].text.strip()

                            file.write(f"Jenjang Pendidikan: {jenjang}\n")
                            file.write(f"Nama Institusi: {institusi}\n")
                            file.write(f"Tahun Masuk: {masuk}\n")
                            file.write(f"Tahun Keluar: {keluar}\n")
                except TimeoutException as e:
                    print(f"TimeoutException: {e} \n ================================================")
                except NoSuchElementException:

                    file.write(f"Jenjang Pendidikan: -\n")
                    file.write(f"Nama Institusi: -\n")
                    file.write(f"Tahun Masuk: -\n")
                    file.write(f"Tahun Keluar: -\n\n")
                # Tambahkan baris kosong di antara setiap entri

                try:
                    riwayat_kursus_diklat = driver.find_element(By.XPATH, '//div[@class="container table-responsive"]/h3[contains(@class, "mt-3") and text()="RIWAYAT KURSUS DAN DIKLAT"]').find_element(By.XPATH, './following-sibling::table[@class="table table-bordered"]').find_elements(By.TAG_NAME, 'tr')
                    for rkd_element in riwayat_kursus_diklat:
                        # Temukan semua kolom <td> di dalam baris
                        cells = rkd_element.find_elements(By.TAG_NAME, 'td')

                        # Pastikan kita memiliki cukup kolom untuk diekstrak
                        if len(cells) == 5:
                            # Ekstrak teks dari setiap sel
                            kursus = cells[0].text.strip()
                            lembaga = cells[1].text.strip()
                            no_sertif = cells[2].text.strip()
                            masuk = cells[3].text.strip()
                            keluar = cells[4].text.strip()

                            file.write(f"Nama Kursus: {kursus}\n")
                            file.write(f"Lembaga Penyelenggara: {lembaga}\n")
                            file.write(f"Nomor Sertifikat: {no_sertif}\n")
                            file.write(f"Tahun Masuk: {masuk}\n")
                            file.write(f"Tahun Keluar: {keluar}\n")
                except TimeoutException as e:
                    print(f"TimeoutException: {e} \n ================================================")
                except NoSuchElementException:

                    file.write(f"Nama Kursus: - \n")
                    file.write(f"Lembaga Penyelenggara: -\n")
                    file.write(f"Nomor Sertifikat: -\n")
                    file.write(f"Tahun Masuk: -\n")
                    file.write(f"Tahun Keluar: -\n\n")
                # Tambahkan baris kosong di antara setiap entri

                try:
                    riwayat_organisasi = driver.find_element(By.XPATH, '//div[@class="container table-responsive"]/h3[contains(@class, "mt-3") and text()="RIWAYAT ORGANISASI"]').find_element(By.XPATH, './following-sibling::table[@class="table table-bordered"]').find_elements(By.TAG_NAME, 'tr')

                    for ro_element in riwayat_organisasi:
                        # Temukan semua kolom <td> di dalam baris
                        cells = ro_element.find_elements(By.TAG_NAME, 'td')

                        # Pastikan kita memiliki cukup kolom untuk diekstrak
                        if len(cells) == 4:
                            # Ekstrak teks dari setiap sel
                            nama_organisasi = cells[0].text.strip()
                            jabatan = cells[1].text.strip()
                            tahun_masuk = cells[2].text.strip()
                            tahun_keluar = cells[3].text.strip()

                            file.write(f"Nama Organisasi: {nama_organisasi}\n")
                            file.write(f"Jabatan: {jabatan}\n")
                            file.write(f"Tahun Masuk: {tahun_masuk}\n")
                            file.write(f"Tahun Keluar: {tahun_keluar}\n")
                except TimeoutException as e:
                    print(f"TimeoutException: {e} \n ================================================")
                except NoSuchElementException:

                    file.write(f"Nama Organisasi: -\n")
                    file.write(f"Jabatan: -\n")
                    file.write(f"Tahun Masuk: -\n")
                    file.write(f"Tahun Keluar: -\n\n")
                # Tambahkan baris kosong di antara setiap entri
                    file.write(f"\n")

                try:
                    riwayat_penghargaan = driver.find_element(By.XPATH, '//div[@class="container table-responsive"]/h3[contains(@class, "mt-3") and text()="RIWAYAT PENGHARGAAN"]').find_element(By.XPATH, './following-sibling::table[@class="table table-bordered"]').find_elements(By.TAG_NAME, 'tr')

                    for rpe_element in riwayat_penghargaan:
                        # Temukan semua kolom <td> di dalam baris
                        cells = rpe_element.find_elements(By.TAG_NAME, 'td')

                        # Pastikan kita memiliki cukup kolom untuk diekstrak
                        if len(cells) == 3:
                            # Ekstrak teks dari setiap sel
                            nama_penghargaan = cells[0].text.strip()
                            lembaga = cells[1].text.strip()
                            tahun = cells[2].text.strip()

                            file.write(f"Nama Penghargaan: {nama_penghargaan}\n")
                            file.write(f"Lembaga: {lembaga}\n")
                            file.write(f"Tahun: {tahun}\n")

                except TimeoutException as e:
                    print(f"TimeoutException: {e} \n ================================================")
                except NoSuchElementException:


                    file.write(f"Nama Penghargaan: -\n")
                    file.write(f"Lembaga: -\n")
                    file.write(f"Tahun: -\n\n")
                # Tambahkan baris kosong di antara setiap entri

                try:
                    program_usulan = driver.find_element(By.XPATH, '//div[@class="container"]/h3[contains(@class, "mt-3") and text()="PROGRAM USULAN"]/following-sibling::li[@class="list-group-item"]').text.strip()

                    print(f"Program Usulan: {program_usulan}\n")
                    file.write(f"Program Usulan: {program_usulan}\n")
                except TimeoutException as e:
                    print(f"TimeoutException: {e} \n ================================================")
                except NoSuchElementException:

                    file.write(f"Program Usulan: -\n")    

                try:
                    riwayat_pasangan = driver.find_element(By.XPATH, '//div[@class="container table-responsive"]/h3[contains(@class, "mt-3") and text()="RIWAYAT PASANGAN"]').find_element(By.XPATH, './following-sibling::table[@class="table table-bordered"]').find_elements(By.TAG_NAME, 'tr')

                    for rpa_element in riwayat_pasangan:
                        # Temukan semua kolom <td> di dalam baris
                        cells = rpa_element.find_elements(By.TAG_NAME, 'td')

                        # Pastikan kita memiliki cukup kolom untuk diekstrak
                        if len(cells) == 3:
                            # Ekstrak teks dari setiap sel
                            nama_pasangan = cells[0].text.strip()
                            status_pasangan = cells[1].text.strip()
                            jumlah_anak = cells[2].text.strip()

                            file.write(f"Nama Pasangan: {nama_pasangan}\n")
                            file.write(f"Status Pasangan: {status_pasangan}\n")
                            file.write(f"Jumlah Anak: {jumlah_anak}\n")
                except TimeoutException as e:
                    print(f"TimeoutException: {e} \n ================================================")

                except NoSuchElementException:
                    file.write(f"Nama Pasangan: -\n")
                    file.write(f"Status Pasangan: -\n")
                    file.write(f"Jumlah Anak: -\n\n")
                    # Tambahkan baris kosong di antara setiap entri
                    file.write(f"\n")

                file.write(f"==================================================== \n\n")    
                print(f"i = {i} dan card = {total_card} iterasi ke = {option_index}")
                # Tampilkan nilai opsi yang dipilih sebelum dan setelah kembali
                print(f"Selected Option Before Back: {selected_option_before_back}")
                
                # Kembali ke halaman sebelumnya
                driver.back()

                # Tunggu hingga elemen <select> muncul setelah kembali
                select_element_after_back = WebDriverWait(driver, 100).until(
                    EC.presence_of_element_located((By.ID, 'filterDapil'))
                )

                # Ganti objek select dengan yang baru
                select = Select(select_element_after_back)

                # Tampilkan nilai opsi yang dipilih setelah kembali
                current_selected_option_after_back = select.first_selected_option.text
                print(f"Selected Option After Back: {current_selected_option_after_back}")

                # Periksa apakah nilai opsi yang dipilih sesuai setelah kembali
                if current_selected_option_after_back != selected_option_before_back:
                    print(f"Nilai opsi tidak sesuai setelah kembali. Menyesuaikan nilai opsi...")
                    select.select_by_visible_text(selected_option_before_back)




                profil_forms = WebDriverWait(driver, 300).until(
                    EC.presence_of_all_elements_located((By.XPATH, '//form[@action="Dct_dpr/profile" and @method="post" and @enctype="multipart/form-data"]'))
                )


# Menutup WebDriver
# driver.quit()

