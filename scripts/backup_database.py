"""Copy the master database to a timestamped backup file."""
import shutil, datetime, os
src = "backend/instance/master_database.db"
ts = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
dst = f"backups/master_{ts}.db"
os.makedirs("backups", exist_ok=True)
shutil.copy(src, dst)
print("Backup written to", dst)
