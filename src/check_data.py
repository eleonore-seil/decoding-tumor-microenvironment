
from pathlib import Path
import gzip

# Folder containing the downloaded datasets
data_dir = Path("data/raw")

files = [
    "GSE120575_Sade_Feldman_melanoma_single_cells_TPM_GEO.txt.gz",
    "GSE120575_patient_ID_single_cells.txt.gz"
]

for filename in files:
    filepath = data_dir / filename

    print(f"\nChecking: {filename}")

    if not filepath.exists():
        print("ERROR: File not found!")
        continue

    print(f"File size: {filepath.stat().st_size / 1024**2:.2f} MB")

    try:
        with gzip.open(filepath, "rt", encoding="utf-8") as file:
            for i in range(5):
                line = file.readline()
                if not line:
                    break
                print(line[:200].rstrip())

        print("SUCCESS: File is readable!")

    except Exception as error:
        print(f"ERROR: {error}")
