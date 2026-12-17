from pathlib import Path

ROOT = Path(__file__).resolve().parent
MODEL_ID = 'HuggingFaceTB/SmolVLM-500M-Instruct'
MODEL_DIR = ROOT / 'weights' / 'SmolVLM-500M-Instruct'
DEVICE = 'cpu'
MAX_IMAGE_SIZE = 768
MAX_TURNS = 3
