import asyncio
import logging
from telegram import Bot
from telegram.constants import ParseMode
from backup import create_backup
from config import TELEGRAM_BOT_TOKEN, TELEGRAM_CHAT_ID

logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)

async def send_backup_notification():
    try:
        logger.info("Начинаем создание бэкапа...")
        backup_result = create_backup()
        
        bot = Bot(token=TELEGRAM_BOT_TOKEN)
        message = backup_result['message']
        
        await bot.send_message(
            chat_id=TELEGRAM_CHAT_ID,
            text=message,
            parse_mode=ParseMode.HTML
        )
        
        logger.info(f"Уведомление отправлено: {message}")
        
        if backup_result['success']:
            logger.info(f"Отправляю файл: {backup_result['path']}")
            
            with open(backup_result['path'], 'rb') as file:
                await bot.send_document(
                    chat_id=TELEGRAM_CHAT_ID,
                    document=file,
                    caption=f" Бэкап: {backup_result['filename']}",
                    read_timeout=60,
                    write_timeout=60,
                    connect_timeout=60,
                    pool_timeout=60
                )
                logger.info("Файл бэкапа отправлен")
        
        return backup_result
        
    except Exception as e:
        logger.error(f"Ошибка при отправке уведомления: {e}", exc_info=True)
        try:
            bot = Bot(token=TELEGRAM_BOT_TOKEN)
            await bot.send_message(
                chat_id=TELEGRAM_CHAT_ID,
                text=f"❌ Критическая ошибка: {str(e)}"
            )
        except:
            pass
        return {'success': False, 'message': str(e)}

async def main():
    result = await send_backup_notification()
    return result

if __name__ == '__main__':
    asyncio.run(main())