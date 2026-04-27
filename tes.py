import os
import re

def find_missing_output():
    existing_files = os.listdir('profil_output')
    existing_numbers = [int(re.search(r'output(\d+)_', file).group(1)) for file in existing_files if re.search(r'output(\d+)_', file)]
    all_numbers = set(range(1, 2326))
    missing_numbers = sorted(all_numbers - set(existing_numbers))
    
    with open('missing_output.txt', 'w') as f:
        for number in missing_numbers:
            f.write(f'Output nomor yang belum ada: {number}\n')

find_missing_output()