import hashlib
from pathlib import Path
import json

def compute_file_hash(file_path: Path) -> str:
    h = hashlib.sha256()
    
    with file_path.open("rb") as f:
        for chunk in iter(lambda: f.read(4096), b""):
            h.update(chunk)

    return h.hexdigest()

def baseline_create(folder: Path):
    baseline = {}
    
    for file_path in folder.rglob("*"):
        if file_path.is_file():
            file_hash = compute_file_hash(file_path)
            baseline[str(file_path)] = file_hash

    with open("baseline.json", "w") as f:
        json.dump(baseline, f, indent=4)

def load_baseline() -> dict:
    with open("baseline.json", "r") as f:
        return json.load(f)

def check(folder: Path):
    baseline = load_baseline()
    new_hashes = {}
    for file in folder.rglob("*"):
        if file.is_file():
            new_hash = compute_file_hash(file)
            if str(file) in baseline:
                if baseline[str(file)] != new_hash:
                    print(f"File {file} has been modified.")
                else:
                    print(f"File {file} is unchanged.")

            else:
                print(f"File {file} is new.")
                
            new_hashes[str(file)] = new_hash
            
    deleted = set(baseline.keys()) - set(new_hashes.keys())
    for file in deleted:
        print(f"File {file} has been deleted.")
        
folder = Path("tests")

baseline_file = Path("baseline.json")

if baseline_file.exists():
    print("Baseline already exists.")
else:
    baseline_create(folder)

    
