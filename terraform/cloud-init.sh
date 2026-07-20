#!/bin/bash

set -e

echo "🚀 Начинаем настройку сервера..."

apt-get update
apt-get upgrade -y

apt-get install -y python3 python3-pip postgresql-client curl wget

useradd -m -s /bin/bash backupbot

mkdir -p /home/backupbot/db_backup_bot/backups
chown -R backupbot:backupbot /home/backupbot/db_backup_bot

cat > /home/backupbot/db_backup_bot/.env << EOF
TELEGRAM_BOT_TOKEN=${telegram_bot_token}
TELEGRAM_CHAT_ID=${telegram_chat_id}
DB_HOST=${db_host}
DB_PORT=${db_port}
DB_NAME=${db_name}
DB_USER=${db_user}
DB_PASSWORD=${db_password}
BACKUP_DIR=/home/backupbot/db_backup_bot/backups
EOF

chown backupbot:backupbot /home/backupbot/db_backup_bot/.env
chmod 600 /home/backupbot/db_backup_bot/.env

pip3 install python-telegram-bot python-dotenv

chown -R backupbot:backupbot /home/backupbot/db_backup_bot

cat > /etc/systemd/system/db-backup-bot.service << 'EOF'
[Unit]
Description=Database Backup Bot
After=network.target

[Service]
Type=oneshot
User=backupbot
WorkingDirectory=/home/backupbot/db_backup_bot
ExecStart=/usr/bin/python3 /home/backupbot/db_backup_bot/bot.py
RemainAfterExit=no

[Install]
WantedBy=multi-user.target
EOF

cat > /etc/systemd/system/db-backup-bot.timer << 'EOF'
[Unit]
Description=Run database backup bot daily
Requires=db-backup-bot.service

[Timer]
OnCalendar=*-*-* 02:00:00
Persistent=true

[Install]
WantedBy=timers.target
EOF

systemctl daemon-reload
systemctl enable db-backup-bot.timer
systemctl start db-backup-bot.timer

echo "✅ Настройка завершена!"