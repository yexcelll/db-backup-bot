import os
import subprocess
from datetime import datetime
from config import DB_HOST, DB_PORT, DB_NAME, DB_USER, DB_PASSWORD, BACKUP_DIR

def create_backup():
    try:
        os.makedirs(BACKUP_DIR, exist_ok=True)
        
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        backup_filename = f"{DB_NAME}_backup_{timestamp}.sql"
        backup_path = os.path.join(BACKUP_DIR, backup_filename)
        
        env = os.environ.copy()
        env['PGPASSWORD'] = DB_PASSWORD
        
        command = [
            '/usr/bin/pg_dump',
            '-h', DB_HOST,
            '-p', DB_PORT,
            '-U', DB_USER,
            '-F', 'p',
            '-f', backup_path,
            DB_NAME
        ]
        
        result = subprocess.run(
            command,
            env=env,
            capture_output=True,
            text=True,
            check=True
        )
        
        file_size = os.path.getsize(backup_path)
        
        return {
            'success': True,
            'filename': backup_filename,
            'path': backup_path,
            'size': file_size,
            'message': f'✅ Бэкап успешно создан: {backup_filename} ({file_size} байт)'
        }
        
    except subprocess.CalledProcessError as e:
        return {
            'success': False,
            'message': f'❌ Ошибка при создании бэкапа: {e.stderr}'
        }
    except Exception as e:
        return {
            'success': False,
            'message': f'❌ Непредвиденная ошибка: {str(e)}'
        }