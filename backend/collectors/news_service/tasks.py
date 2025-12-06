
from celery import shared_task
from .service import NewsService
import logging

logger = logging.getLogger(__name__)

@shared_task
def collect_news_task(query=None):
    """
    Celery task to collect news.
    """
    try:
        service = NewsService()
        count = service.collect_news(query=query)
        return f"Successfully collected {count} news articles."
    except Exception as e:
        logger.error(f"Error in collect_news_task: {str(e)}")
        return f"Failed to collect news: {str(e)}"
