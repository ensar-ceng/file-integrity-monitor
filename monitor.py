import hashlib
import json
from pathlib import Path
from datetime import datetime
import argparse

parser = argparse.ArgumentParser(description="File Integrity Monitor")
parser.add_argument("-f", "--folder", type=str, required=True, help="Folder to monitor")
args = parser.parse_args()

folder = Path(args.folder)

old_files = {}
new_files = {}

def list_files(folder):
    for item in folder.iterdir():
        if item.is_file() and item.name != "hashes.json" and item.name != "changes.log":
            new_files[item.name] = hash_file(item)
            print(f"{item.name}: {new_files[item.name]}")

def hash_file(file):
    hash_object = hashlib.sha256()
    with open(file, "rb") as f:
        while chunk := f.read(8192):
            hash_object.update(chunk)

    return hash_object.hexdigest()

def save_hashes_to_json(files):
    with open("hashes.json", "w") as f:
        json.dump(files, f, indent=4)

def compare_files(old_files, new_files):
    for file_name, old_hash in old_files.items():
        if file_name not in new_files:
            print(f"File deleted: {file_name}")
            log_changes(f"File deleted: {file_name}")

        elif old_hash != new_files[file_name]:
            print(f"File modified: {file_name}")
            log_changes(f"File modified: {file_name}")

    for file_name in new_files:
        if file_name not in old_files:
            print(f"New file added: {file_name}")
            log_changes(f"New file added: {file_name}")

def load_hashes_from_json():
    if Path("hashes.json").exists():
        with open("hashes.json", "r") as f:
            return json.load(f)
        
    return {}

def log_changes(message):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open("changes.log", "a") as log_file:
        log_file.write(f"[{timestamp}] {message}\n")

if __name__ == "__main__":
    old_files = load_hashes_from_json()
    list_files(folder)
    compare_files(old_files, new_files)
    save_hashes_to_json(new_files)
