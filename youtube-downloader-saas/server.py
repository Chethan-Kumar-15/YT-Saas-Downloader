from pathlib import Path
import sys

# Ensure project root is on PYTHONPATH so imports resolve reliably
ROOT = Path(__file__).resolve().parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from backend.main import app  # expose FastAPI app as 'app'
