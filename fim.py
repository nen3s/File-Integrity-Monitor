import hashlib
from pathlib import Path
import json

def compute_file_hash(file_path: Path) -> str:
    h = hashlib.sha256()
    
    with file_path.open("rb") as f:
        for chunk in iter(lambda: f.read(4096), b""):
            h.update(chunk)

    return h.hexdigest()

baseline = {}
folder = Path("tests")
for file in folder.rglob("*"):
    if file.is_file():
        file_hash = compute_file_hash(file)
        print(f"File: {file}, Hash: {file_hash}")
        baseline[str(file)] = file_hash

with open("baseline.json", "w") as f:
    json.dump(baseline, f)
    
