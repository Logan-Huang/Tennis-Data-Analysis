import requests
import zipfile
import io
import os

repo_zip = "https://github.com/JeffSackmann/tennis_atp/archive/refs/heads/master.zip"
output_dir = "Tennis-Data-Analysis/tennis_csv_data"

r = requests.get(repo_zip)
r.raise_for_status()

with zipfile.ZipFile(io.BytesIO(r.content)) as z:
    for file in z.namelist():
        if file.lower().endswith(".csv"):
            filename = os.path.basename(file)
            print("CSV extracted: ", filename)
            if filename:
                z.extract(file, output_dir)

print("Repository downloaded and extracted")