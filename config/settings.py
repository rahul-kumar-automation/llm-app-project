from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT_DIR / "data"
PDF_PATH = DATA_DIR / "mlintro.pdf"
CHUNK_SIZE = 1000
CHUNK_OVERLAP = 200