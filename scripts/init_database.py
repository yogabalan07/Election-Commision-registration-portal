"""Initialize the master SQLite database."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "backend"))
from utils.database import init_db
init_db("backend/instance/master_database.db")
print("Database initialized.")
