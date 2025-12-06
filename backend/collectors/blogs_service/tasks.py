
from celery import shared_task
from .service import BlogsService
import logging

logger = logging.getLogger(__name__)

@shared_task
def collect_blogs_task(query=None):
    """
    Celery task to collect blog posts.
    """
    try:
        service = BlogsService()
        # Blogs service currently doesn't support dynamic search, just standard RSS
        count = service.collect_all() 
        return f"Successfully collected {count} blog posts."
    except Exception as e:
        logger.error(f"Error in collect_blogs_task: {str(e)}")
        return f"Failed to collect blogs: {str(e)}"
