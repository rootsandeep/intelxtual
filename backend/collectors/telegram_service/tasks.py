
from celery import shared_task
from .service import TelegramService
import logging

logger = logging.getLogger(__name__)

@shared_task
def collect_telegram_task(query=None):
    """
    Celery task to collect Telegram messages.
    """
    try:
        service = TelegramService()
        # Telegram service currently uses pre-defined channels
        count = service.collect_messages()
        return f"Successfully collected {count} Telegram messages."
    except Exception as e:
        logger.error(f"Error in collect_telegram_task: {str(e)}")
        return f"Failed to collect Telegram messages: {str(e)}"
