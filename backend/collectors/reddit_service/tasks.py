
from celery import shared_task
from .service import RedditService
import logging

logger = logging.getLogger(__name__)

@shared_task
def collect_reddit_task(query=None):
    """
    Celery task to collect Reddit posts.
    """
    try:
        service = RedditService()
        count = service.collect_posts(query=query)
        return f"Successfully collected {count} Reddit posts."
    except Exception as e:
        logger.error(f"Error in collect_reddit_task: {str(e)}")
        return f"Failed to collect Reddit posts: {str(e)}"
