import os
import shutil
import zipfile
from datetime import datetime

DATA = ["electricity_data.txt", "meter_data.txt"]
FOLDER = "backups"

def create_backup():
    os.makedirs(FOLDER, exist_ok=True)
    name = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    path = os.path.join(FOLDER, name + ".zip")

    with zipfile.ZipFile(path, 'w') as z:
        for file in DATA:
            if os.path.exists(file):
                z.write(file)

    files = sorted(os.listdir(FOLDER))
    for old in files[:-5]:
        os.remove(os.path.join(FOLDER, old))

    print("Backup created successfully!")

def list_backups():
    os.makedirs(FOLDER, exist_ok=True)
    files = sorted(os.listdir(FOLDER))
    if not files:
        print("No backups found")
    else:
        for file in files:
            print(file)

def restore_backup(name):
    path = os.path.join(FOLDER, name)

    if not os.path.isfile(path) or not zipfile.is_zipfile(path):
        print("Backup not found!")
        return

    with zipfile.ZipFile(path, 'r') as z:
        if any(os.path.basename(f) not in DATA for f in z.namelist()):
            print("Invalid backup contents!")
            return
        z.extractall(".")

    print("Data restored successfully!")