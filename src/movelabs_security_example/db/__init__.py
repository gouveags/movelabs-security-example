from pathlib import Path

from movelabs_security_example.db.json_store import JSONDatabase

DB_DIR = Path(__file__).parent / "data"
db = JSONDatabase(DB_DIR)
