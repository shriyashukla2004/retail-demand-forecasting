from pathlib import Path #This automatically finds the project root no matter where the project is cloned
ROOT_DIR = Path(__file__).resolve().parents.parent
DATA_DIR = ROOT_DIR / "data"
RAW_DATA_DIR = DATA_DIR / "raw"
PROCESSED_DATA_DIR = DATA_DIR / "processed"
