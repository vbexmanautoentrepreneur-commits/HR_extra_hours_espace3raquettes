# services/backup_service.py

import shutil
from pathlib import Path
from datetime import datetime
from config import DATABASE_FILE


class BackupService:

    @staticmethod
    def create_backup():
        db_file = Path(DATABASE_FILE)
        if not db_file.exists():
            return

        backup_dir = Path("backups")
        backup_dir.mkdir(exist_ok=True)
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        backup_file = backup_dir / f"{db_file.stem}_{timestamp}.db"
        shutil.copy2(db_file, backup_file)
        print(f"Backup créé : {backup_file}")

    @staticmethod
    def cleanup(max_backups=10):
        backup_dir = Path("backups")
        db_file = Path(DATABASE_FILE)
        files = sorted(backup_dir.glob(f"{db_file.stem}_*.db"), key=lambda x: x.stat().st_mtime, reverse=True)
        for file in files[max_backups:]:
            file.unlink()