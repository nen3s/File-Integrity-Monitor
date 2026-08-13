import hashlib
from pathlib import Path

def compute_file_hash(file_path: Path) -> str:
    h = hashlib.sha256()
    
    with file_path.open("rb") as f:
        for chunk in iter(lambda: f.read(4096), b""):
            h.update(chunk)

    return h.hexdigest()

folder = Path("tests")
for file in folder.rglob("*"):
    if file.is_file():
        file_hash = compute_file_hash(file)
        print(f"File: {file}, Hash: {file_hash}")
        
        

