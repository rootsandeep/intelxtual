
from celery import shared_task
from .service import YouTubeService
import logging

logger = logging.getLogger(__name__)

@shared_task
def collect_youtube_task(query=None):
    """
    Celery task to collect YouTube videos.
    """
    try:
        service = YouTubeService()
        count = service.collect_videos(query=query)
        return f"Successfully collected {count} YouTube videos."
    except Exception as e:
        logger.error(f"Error in collect_youtube_task: {str(e)}")
        return f"Failed to collect YouTube videos: {str(e)}"
