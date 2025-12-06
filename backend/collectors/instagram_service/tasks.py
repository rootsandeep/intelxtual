
from celery import shared_task
from .service import InstagramService
import logging

logger = logging.getLogger(__name__)

@shared_task
def collect_instagram_task(query=None):
    """
    Celery task to collect Instagram posts.
    """
    try:
        service = InstagramService()
        # Instagram service currently uses pre-defined accounts/hashtags
        count = service.collect_all()
        return f"Successfully collected {count} Instagram posts."
    except Exception as e:
        logger.error(f"Error in collect_instagram_task: {str(e)}")
        return f"Failed to collect Instagram posts: {str(e)}"
