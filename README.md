#  Database Backup Bot

Автоматизированный бот для создания бэкапов PostgreSQL базы данных с отправкой уведомлений в Telegram.

![Python](https://img.shields.io/badge/Python-3.8+-blue?logo=python)
![Terraform](https://img.shields.io/badge/Terraform-1.0+-purple?logo=terraform)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-12+-blue?logo=postgresql)
![Telegram](https://img.shields.io/badge/Telegram-Bot-blue?logo=telegram)
![Yandex Cloud](https://img.shields.io/badge/Yandex-Cloud-red?logo=yandex)
![License](https://img.shields.io/badge/License-MIT-green)

##  Описание

Проект автоматизирует процесс создания резервных копий PostgreSQL базы данных с отправкой уведомлений и файлов бэкапов в Telegram. Инфраструктура разворачивается через Terraform на Yandex Cloud.

## ✨ Возможности

- 🔄 **Автоматические бэкапы** по расписанию (по умолчанию каждый день в 02:00 UTC)
- 📱 **Уведомления в Telegram** с результатом операции
-  **Отправка файла бэкапа** в Telegram
- 🔐 **Безопасное хранение** credentials в `.env` файле
- ️ **Infrastructure as Code** через Terraform
- 🐧 **Ubuntu 22.04 LTS** с systemd таймерами
- 📊 **Логирование** всех операций

## 🏗️ Архитектура
┌─────────────────────────────────────────────────────────────┐
│ Yandex Cloud                                                │
│                                                             │
│ ┌──────────────────────────────────────────────────────┐    │
│ │ Virtual Machine (Ubuntu 22.04)                       │    │
│ │                                                      │    │
│ │ ──────────────┐ ┌──────────────┐ ┌───────────┐       │    │
│ │ │ PostgreSQL  │ │ Backup Bot   │ │ systemd   │       │    │
│ │ │ Database    │ │ (Python)     │ │ timer     │       │    │
│ │ └────────────── └──────────────┘ └───────────┘       │    │
│ │                                                      │    │
│ └──────────────────────────────────────────────────────┘    │
│ │                                                           │
│ ▼                                                           │
│ ┌──────────────┐                                            │
│ │ Telegram     │                                            │
│ │ Bot          │                                            │
│ └──────────────┘                                            │
└─────────────────────────────────────────────────────────────


## 📁 Структура проекта

db-backup-bot/
├── terraform/ # Terraform конфигурация
│ ├── main.tf # Основные ресурсы
│ ├── variables.tf # Переменные
│ ├── outputs.tf # Выводы
│ ├── providers.tf # Провайдеры
│ ├── cloud-init.sh # Скрипт инициализации VM
│ └── terraform.tfvars.example # Пример переменных
├── bot.py # Основной бот
├── backup.py # Логика создания бэкапов
├── config.py # Конфигурация
├── requirements.txt # Python зависимости
├── .env.example # Пример переменных окружения
├── .gitignore # Git игнор
└── README.md # Документация


## 🚀 Быстрый старт

### Предварительные требования

- [Python 3.8+](https://www.python.org/downloads/)
- [Terraform 1.0+](https://www.terraform.io/downloads)
- [Yandex Cloud CLI](https://cloud.yandex.ru/docs/cli/quickstart)
- Аккаунт в [Yandex Cloud](https://cloud.yandex.ru/)
- Telegram Bot Token (от [@BotFather](https://t.me/BotFather))
- Telegram Chat ID (от [@userinfobot](https://t.me/userinfobot))

### 1. Клонирование репозитория

```bash
git clone https://github.com/your-username/db-backup-bot.git
cd db-backup-bot

### 2. Настройка переменных окружения

    cp .env.example .env
    # Отредактируй .env и вставь свои данные
    nano .env

### 3. Настройка Terraform

    cd terraform
    cp terraform.tfvars.example terraform.tfvars
    # Отредактируй terraform.tfvars и вставь свои данные
    nano terraform.tfvars

### 4. Инициализация и развертывание

    terraform init
    terraform plan
    terraform apply

### 5. Проверка 

    # Подключение к VM
    ssh ubuntu@<vm_external_ip>

    # Проверка статуса timer
    sudo systemctl status db-backup-bot.timer

    # Ручной запуск бэкапа
    sudo systemctl start db-backup-bot.service

    # Просмотр логов
    journalctl -u db-backup-bot.service -f

📝 Использование

Автоматические бэкапы

    Бэкапы создаются автоматически по расписанию (по умолчанию каждый день в 02:00 UTC).

Ручной запуск

    sudo systemctl start db-backup-bot.service

Просмотр логов

    # Последние 50 строк
    journalctl -u db-backup-bot.service -n 50

    # В реальном времени
    journalctl -u db-backup-bot.service -f

Управление timer

    # Статус
    sudo systemctl status db-backup-bot.timer

    # Следующий запуск
    sudo systemctl list-timers db-backup-bot.timer

    # Остановить
    sudo systemctl stop db-backup-bot.timer

    # Запустить
    sudo systemctl start db-backup-bot.timer

🧹 Обслуживание

Очистка старых бэкапов

    # Удалить бэкапы старше 7 дней
    find /home/backupbot/db_backup_bot/backups/ -name "*.sql" -mtime +7 -delete

    # Или удалить все бэкапы
    sudo rm /home/backupbot/db_backup_bot/backups/backup_demo_backup_*.sql

Обновление бота

    # Подключиться к VM
    ssh ubuntu@<vm_external_ip>

    # Обновить код
    cd /home/backupbot/db_backup_bot
    sudo nano bot.py  # Внести изменения

    # Перезапустить сервис
    sudo systemctl restart db-backup-bot.service

🗑️ Удаление инфраструктуры

    cd terraform
    terraform destroy

⚠️ Внимание: Эта команда удалит все созданные ресурсы в Yandex Cloud!

🔒 Безопасность
    ✅ Credentials хранятся в .env файле (не коммитится в Git)
    ✅ SSH доступ только по ключу
    ✅ Security Group ограничивает входящий трафик (только SSH)
    ✅ Service account с минимальными правами
    ✅ Файл .env имеет права 600 (только владелец может читать)

🛠️ Технологии
    Python 3.8+ - язык программирования
    python-telegram-bot - библиотека для Telegram API
    python-dotenv - управление переменными окружения
    Terraform - Infrastructure as Code
    Yandex Cloud - облачная платформа
    PostgreSQL - база данных
    systemd - управление сервисами
    Ubuntu 22.04 LTS - операционная система

📝 Лицензия

    Этот проект лицензирован под MIT License - см. файл LICENSE для деталей.

🤝 Вклад в проект

    Pull requests приветствуются! Для крупных изменений, пожалуйста, сначала откройте issue для обсуждения.

📞 Поддержка

Если у вас есть вопросы или проблемы:
📧 Email: velichkinyaroslav05@mail.ru
💬 Telegram: @plus_vaybik
🐛 Issues: GitHub Issues

🙏 Благодарности

Yandex Cloud за облачную инфраструктуру
Telegram за отличный API
HashiCorp за Terraform
