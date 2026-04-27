from google.cloud import storage
import os

def upload_blob(bucket_name, source_folder_name):
    """Uploads a folder to a Google Cloud Storage bucket."""
    storage_client = storage.Client()
    bucket = storage_client.bucket(bucket_name)

    for root, _, files in os.walk(source_folder_name):
        for file in files:
            local_file_path = os.path.join(root, file)
            relative_path = os.path.relpath(local_file_path, source_folder_name)

            # Extracting subfolder structure dynamically
            relative_folder = os.path.dirname(relative_path)

            parent_folder = "img/dct_dpr/photo"  # Replace with your desired parent folder name
            blob_name = os.path.join(parent_folder, relative_folder, file).replace("\\", "/")

            # Checking if the object already exists in GCS
            blob = bucket.blob(blob_name)
            if not blob.exists():
                blob.upload_from_filename(local_file_path)
                print(f"File {local_file_path} uploaded to {parent_folder}/{relative_folder}/{file}")
            else:
                print(f"File {local_file_path} already exists at {parent_folder}/{relative_folder}/{file}. Skipped.")

# Replace these values with your own
bucket_name = 'siapaitu'
source_folder_name = 'C:/xampp/htdocs/siapaitu/dct_dpr/foto_dpr/photo'

upload_blob(bucket_name, source_folder_name)